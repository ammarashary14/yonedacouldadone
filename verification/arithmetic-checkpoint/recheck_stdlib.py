"""Standard-library recheck of the square-root family certificates (chapter 1):
c1 = 2*pi*tan(pi*sqrt2), c2 = 4*pi*tan(2*pi*sqrt2).

1. Recomputes every scaled monomial with Python's decimal module and compares it with the stored
   rounded integer (consistency check; the certificate's own enclosure uses MPFI).
2. Checks the lattice certificate exactly with integers: the transform is unimodular, and every
   Gram-Schmidt squared length of the transformed basis exceeds m(m+4)H^2/4.
"""
import json, sys
from decimal import Decimal, getcontext
from fractions import Fraction

def pi_agm(prec):
    getcontext().prec = prec
    a = Decimal(1); b = Decimal(1) / Decimal(2).sqrt(); t = Decimal(1) / 4; p = Decimal(1)
    for _ in range(max(8, prec.bit_length() + 2)):
        an = (a + b) / 2; b = (a * b).sqrt(); t -= p * (a - an) ** 2; a = an; p *= 2
    return (a + b) ** 2 / (4 * t)

def sin_cos(x, prec):
    eps = Decimal(10) ** (-(prec - 8))
    s = Decimal(0); c = Decimal(0); term = Decimal(1); n = 0
    while True:
        if n % 2 == 0: c += term if (n // 2) % 2 == 0 else -term
        else:          s += term if (n // 2) % 2 == 0 else -term
        n += 1; term = term * x / n
        if abs(term) < eps and n > 2 * abs(x): break
    return s, c

def bareiss_minors(M):
    """Leading principal minors of an integer matrix (no pivoting; raises if a pivot is zero)."""
    a = [row[:] for row in M]; n = len(a); prev = 1; out = []
    for k in range(n):
        d = a[k][k]
        if d == 0: raise ArithmeticError("zero pivot")
        out.append(d)
        for i in range(k + 1, n):
            aik = a[i][k]
            row_i = a[i]; row_k = a[k]
            for j in range(k + 1, n):
                row_i[j] = (d * row_i[j] - aik * row_k[j]) // prev
        prev = d
    return out

def det_bareiss(M):
    a = [row[:] for row in M]; n = len(a); prev = 1; sign = 1
    for k in range(n):
        if a[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if a[i][k]), None)
            if piv is None: return 0
            a[k], a[piv] = a[piv], a[k]; sign = -sign
        d = a[k][k]
        for i in range(k + 1, n):
            aik = a[i][k]
            for j in range(k + 1, n):
                a[i][j] = (d * a[i][j] - aik * a[k][j]) // prev
        prev = d
    return sign * a[n - 1][n - 1]

def check(path):
    rec = json.load(open(path))
    d, k, H, m = rec['degree'], rec['bits'], int(rec['H']), rec['m']
    vals = [int(v) for v in rec['rounded']]
    T = [[int(v) for v in row] for row in rec['basis_transform']]
    assert m == len(vals) == len(T) == (d + 1) * (d + 2) // 2
    # 1. decimal recomputation
    prec = int(k * 0.30103) + 120
    pi = pi_agm(prec + 20); getcontext().prec = prec
    r2 = Decimal(2).sqrt()
    def c(n):
        s, co = sin_cos(n * pi * r2, prec)
        return 2 * n * pi * s / co
    x, y = c(1), c(2)
    scale = Decimal(2) ** k
    worst = Decimal(0)
    for (i, j), rounded in zip(((s - j, j) for s in range(d + 1) for j in range(s + 1)), vals):
        worst = max(worst, abs(x ** i * y ** j * scale - rounded))
    assert worst < Decimal("0.5000001"), worst
    # 2. exact lattice certificate
    assert abs(det_bareiss(T)) == 1
    B = [row + [sum(a * b for a, b in zip(row, vals))] for row in T]
    G = [[sum(a * b for a, b in zip(u, v)) for v in B] for u in B]
    minors = [1] + bareiss_minors(G)
    assert min(minors) > 0
    D = [Fraction(b, a) for a, b in zip(minors, minors[1:])]
    assert all(4 * q > m * (m + 4) * H * H for q in D)
    assert min(D) == Fraction(*map(int, rec['gram_min']))
    # largest H this transform certifies
    best = min((4 * q.numerator) // (m * (m + 4) * q.denominator) for q in D)
    from math import isqrt
    print("degree<=%d bits=%d: %d monomials within 1/2 (largest distance %.6f); transform unimodular; "
          "stated height %d certified (this basis certifies up to %d)" % (d, k, m, worst, H, isqrt(best)))

for p in sys.argv[1:]:
    check(p)
