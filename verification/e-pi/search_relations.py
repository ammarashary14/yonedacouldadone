#!/usr/bin/env python3
"""Search for integer polynomial relations among several classical constants.

Same verified method as search_e_pi.py (see README.md): exact integer lattice
reduction, then an exact certificate that does not rely on the reduction.
Each tuple below is one whose algebraic independence is predicted by
Schanuel's conjecture and, as far as this project knows, is open.

usage: python3 search_relations.py NAME DEG DIGITS
NAME is a '+'-joined list from: e pi ln2 ln3 e^e e^(pi^2)
"""
import sys, time
from math import isqrt
from itertools import product
from search_e_pi import lll_integral, bareiss_minors, pi_fixed, e_fixed, arctan_inv

GUARD = 40

def exp_fixed(x, prec):            # x: integer scaled by 10^prec ; returns exp(x/10^prec)*10^prec
    one = 10 ** prec
    # argument reduction by 2^k
    k = max(0, x.bit_length() - one.bit_length() + 8)
    x >>= k
    term = one; total = one; n = 1
    while term:
        term = term * x // (one * n)
        total += term
        n += 1
    for _ in range(k):
        total = total * total // one
    return total

def atanh_inv(x, prec):            # atanh(1/x)*10^prec
    one = 10 ** prec
    term = one // x; total = term; x2 = x * x; k = 1
    while term:
        term //= x2; k += 2
        total += term // k
    return total

def constant(name, prec):
    g = prec + GUARD
    one = 10 ** g
    if name == 'pi':
        a, b = pi_fixed(g, 0), pi_fixed(g, 1)
        assert abs(a - b) <= 10
        v = a
    elif name == 'e':
        v = e_fixed(g)
    elif name == 'ln2':
        v = 2 * atanh_inv(3, g)
    elif name == 'ln3':
        v = 2 * atanh_inv(2, g)
    elif name == 'e^e':
        v = exp_fixed(e_fixed(g), g)
    elif name == 'e^(pi^2)':
        p = pi_fixed(g, 0)
        v = exp_fixed(p * p // one, g)
    else:
        raise SystemExit('unknown constant ' + name)
    return v // 10 ** (GUARD - 20)      # keep 20 guard digits, as in search_e_pi

def run(names, deg, digits):
    t0 = time.time()
    prec = digits + 20
    one = 10 ** prec
    consts = [constant(nm, digits) for nm in names]
    mons = [m for m in product(range(deg + 1), repeat=len(names)) if sum(m) <= deg]
    def power(x, k):
        r = one
        for _ in range(k):
            r = r * x // one
        return r
    vals = []
    for m in mons:
        v = one
        for c, k in zip(consts, m):
            v = v * power(c, k) // one
        vals.append((v + 5 * 10 ** 19) // 10 ** 20)
    n = len(mons)
    basis = [[1 if i == j else 0 for j in range(n)] + [vals[i]] for i in range(n)]
    lll_integral(basis)
    U = [row[:-1] for row in basis]
    assert abs(bareiss_minors(U)[-1]) == 1
    for row in basis:
        assert row[-1] == sum(c * v for c, v in zip(row[:-1], vals))
    G = [[sum(x * y for x, y in zip(u, v)) for v in basis] for u in basis]
    d = [1] + bareiss_minors(G)
    lam_sq = min(d[i] // d[i - 1] for i in range(1, n + 1))
    # allow an error of up to 2 units in each rounded monomial (products of truncated values)
    denom = n + (5 * n) ** 2 // 4 + 1
    H = isqrt(lam_sq // denom)
    while H * H * denom >= lam_sq:
        H -= 1
    short = basis[0]
    print(f"{'+'.join(names)}: deg<={deg}, {n} monomials, scale 10^{digits}; first vector max|coeff|="
          f"{float(max(abs(c) for c in short[:-1])):.2e}, last coord={float(short[-1]):.2e}; "
          f"VERIFIED: no relation with all |coefficients| <= {float(H):.2e}  ({time.time()-t0:.0f}s)", flush=True)

if __name__ == '__main__':
    run(sys.argv[1].split('+'), int(sys.argv[2]), int(sys.argv[3]))
