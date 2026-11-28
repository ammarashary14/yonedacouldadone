#!/usr/bin/env python3
"""Search for integer polynomial relations P(e, pi) = 0 of bounded total degree.

Pure Python, exact integer arithmetic only (no third-party packages).

Method. Let v_1..v_n be the monomials e^a pi^b with a+b <= deg, and let
V_i = round(C * v_i) for a large integer scale C.  Reduce the lattice with
basis rows (unit vector e_i, V_i) by the all-integer LLL algorithm
(Cohen, A Course in Computational Algebraic Number Theory, Alg. 2.6.7,
delta = 3/4).  For an LLL-reduced basis every nonzero lattice vector x has
|x|^2 >= |b_1|^2 / 2^(n-1).

If sum a_i v_i = 0 with integers |a_i| <= H, not all zero, then the lattice
vector sum a_i * row_i has first n coordinates a and last coordinate
sum a_i (V_i - C v_i), of absolute value <= n*H/2.  So its squared norm is
<= H^2 (n + n^2/4).  Hence no such relation exists whenever

    H^2 (n + n^2/4) < |b_1|^2 / 2^(n-1).

The script prints the largest power of ten H that this excludes.  The scaled
constants are computed with guard digits and cross-checked by two different
formulas for pi, so each V_i is the correctly rounded value up to an error
far below 1/2 in the last place being irrelevant: an error of at most 1 in
V_i changes the last coordinate by at most n*H, which the script accounts for
by using the weaker bound H^2 (n + (1.5 n)^2).
"""
import sys, time
from math import isqrt

def arctan_inv(x, prec):          # atan(1/x) * 10^prec, integer
    one = 10 ** prec
    term = one // x
    total = term
    x2 = x * x
    k = 1
    sign = -1
    while term:
        term //= x2
        k += 2
        total += sign * (term // k)
        sign = -sign
    return total

def pi_fixed(prec, formula=0):
    g = prec + 30
    if formula == 0:   # Machin
        p = 4 * (4 * arctan_inv(5, g) - arctan_inv(239, g))
    else:              # Stormer
        p = 4 * (44 * arctan_inv(57, g) + 7 * arctan_inv(239, g)
                 - 12 * arctan_inv(682, g) + 24 * arctan_inv(12943, g))
    return p // 10 ** 30

def e_fixed(prec):
    g = prec + 30
    one = 10 ** g
    term = one
    total = one
    k = 1
    while term:
        term //= k
        total += term
        k += 1
    return total // 10 ** 30

def lll_integral(b):
    """All-integer LLL (Cohen 2.6.7). b: list of integer row vectors, modified in place."""
    n = len(b)
    dot = lambda u, v: sum(x * y for x, y in zip(u, v))
    d = [1] + [0] * n            # d[0]=1, d[i] for i=1..n
    lam = [[0] * n for _ in range(n)]
    k = 1
    kmax = 0
    d[1] = dot(b[0], b[0])
    def red(k, l):
        if 2 * abs(lam[k][l]) > d[l + 1]:
            q = (2 * lam[k][l] + d[l + 1]) // (2 * d[l + 1])
            b[k] = [x - q * y for x, y in zip(b[k], b[l])]
            lam[k][l] -= q * d[l + 1]
            for i in range(l):
                lam[k][i] -= q * lam[l][i]
    def swap(k):
        b[k], b[k - 1] = b[k - 1], b[k]
        for j in range(k - 1):
            lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
        l = lam[k][k - 1]
        B = (d[k - 1] * d[k + 1] + l * l) // d[k]
        for i in range(k + 1, kmax + 1):
            t = lam[i][k]
            lam[i][k] = (d[k + 1] * lam[i][k - 1] - l * t) // d[k]
            lam[i][k - 1] = (B * t + l * lam[i][k]) // d[k + 1]
        d[k] = B
    while k < n:
        if k > kmax:
            kmax = k
            for j in range(k + 1):
                u = dot(b[k], b[j])
                for i in range(j):
                    u = (d[i + 1] * u - lam[k][i] * lam[j][i]) // d[i]
                if j < k:
                    lam[k][j] = u
                else:
                    d[k + 1] = u
                    if u == 0:
                        raise ValueError("dependent rows")
        while True:
            red(k, k - 1)
            if 4 * d[k + 1] * d[k - 1] < 3 * d[k] * d[k] - 4 * lam[k][k - 1] ** 2:
                swap(k)
                k = max(1, k - 1)
            else:
                for l in range(k - 2, -1, -1):
                    red(k, l)
                k += 1
                break
    return b

def run(deg, digits):
    t0 = time.time()
    prec = digits + 20
    P0, P1 = pi_fixed(prec, 0), pi_fixed(prec, 1)
    assert abs(P0 - P1) <= 10, "pi cross-check failed"
    E = e_fixed(prec)
    one = 10 ** prec
    mons = [(a, bb) for a in range(deg + 1) for bb in range(deg + 1 - a)]
    def power(x, k):
        r = one
        for _ in range(k):
            r = r * x // one
        return r
    vals = []
    for a, bb in mons:
        v = power(E, a) * power(P0, bb) // one
        vals.append((v + 5 * 10 ** 19) // 10 ** 20)      # scale C = 10^digits
    n = len(mons)
    basis = [[1 if i == j else 0 for j in range(n)] + [vals[i]] for i in range(n)]
    lll_integral(basis)
    # --- independent verification, not relying on the correctness of LLL ---
    # (1) the reduced rows generate the same lattice: U = first n columns is
    #     unimodular and the last column equals U * vals.
    U = [row[:-1] for row in basis]
    assert abs(bareiss_minors(U)[-1]) == 1, "transformation is not unimodular"
    for row in basis:
        assert row[-1] == sum(c * v for c, v in zip(row[:-1], vals)), "last column mismatch"
    # (2) for ANY basis, every nonzero lattice vector x has
    #     |x|^2 >= min_i |b_i^*|^2 = min_i d_i / d_{i-1},
    #     with d_i the leading principal minors of the Gram matrix.
    G = [[sum(x * y for x, y in zip(u, v)) for v in basis] for u in basis]
    d = [1] + bareiss_minors(G)
    # largest integer m with m <= d_i/d_{i-1} for all i
    lam_sq = min(d[i] // d[i - 1] for i in range(1, n + 1))
    # a relation with |a_i| <= H gives a lattice vector with |x|^2 <= H^2 (n + (1.5 n)^2)
    bound_sq = lam_sq // (n + (9 * n * n + 3) // 4 + 1)
    H = isqrt(bound_sq)
    if H * H * (n + (9 * n * n + 3) // 4 + 1) >= lam_sq:
        H -= 1
    coeffs = basis[0][:-1]
    print(f"deg<={deg}: {n} monomials, scale 10^{digits}; first reduced vector has "
          f"max|coeff|={max(abs(c) for c in coeffs)}, last coord={basis[0][-1]}; "
          f"VERIFIED: no relation with all |coefficients| <= {H} (~10^{len(str(H))-1})  ({time.time()-t0:.0f}s)", flush=True)
    return H

def bareiss_minors(M):
    """Leading principal minors of a square integer matrix, by fraction-free elimination
    without pivoting (valid when all leading minors are nonzero, as for a Gram matrix
    of independent vectors; asserts otherwise)."""
    A = [row[:] for row in M]
    n = len(A)
    prev = 1
    minors = []
    for k in range(n):
        assert A[k][k] != 0, "zero leading minor (pivoting would be needed)"
        minors.append(A[k][k])
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return minors

def selftest():
    # a planted relation must be found: 1 + phi - phi^2 = 0 for the golden ratio
    digits = 60
    one = 10 ** digits
    phi = (one + isqrt(5 * one * one)) // 2
    vals = [one, phi, phi * phi // one]
    basis = [[1 if i == j else 0 for j in range(3)] + [vals[i]] for i in range(3)]
    lll_integral(basis)
    v = basis[0][:-1]
    assert v in ([1, 1, -1], [-1, -1, 1]), v
    print("selftest: planted relation 1 + phi - phi^2 = 0 recovered", flush=True)

if __name__ == "__main__":
    selftest()
    jobs = [(2, 90), (3, 150), (4, 225), (5, 315)]
    if len(sys.argv) > 1:
        jobs = [(int(sys.argv[1]), int(sys.argv[2]))]
    for deg, digits in jobs:
        run(deg, digits)
