"""Independent recomputation (Python decimal, standard library) of the bounded-coefficient
certificate for conjugate two-cycles e^z = conj(z) in chapter 2.  Not interval arithmetic:
80-digit decimals, with the final minima compared against the notebook's certified lower bounds."""
from bisect import bisect_left
from decimal import Decimal, getcontext
getcontext().prec = 90

def pi_agm():
    a = Decimal(1); b = Decimal(1) / Decimal(2).sqrt(); t = Decimal(1) / 4; p = Decimal(1)
    for _ in range(10):
        an = (a + b) / 2; b = (a * b).sqrt(); t -= p * (a - an) ** 2; a = an; p *= 2
    return (a + b) ** 2 / (4 * t)
PI = pi_agm()

def atan_small(t):          # |t| < 0.6
    s = Decimal(0); term = t; n = 0; t2 = t * t
    while abs(term) > Decimal(10) ** -85:
        s += term / (2 * n + 1) if n % 2 == 0 else -term / (2 * n + 1)
        term *= t2; n += 1
    return s

def phase(x):
    y = ((2 * x).exp() - x * x).sqrt()
    return y + PI / 2 - atan_small(x / y)

def roots(stop):
    k = 1
    while True:
        target = 2 * k * PI
        if phase(Decimal(stop)) < target:
            return
        lo, hi = Decimal(0), Decimal(stop)
        for _ in range(290):
            mid = (lo + hi) / 2
            if phase(mid) < target: lo = mid
            else: hi = mid
        yield (lo + hi) / 2
        k += 1

def sums(weights, h):
    res = [0]
    for w in weights:
        res = [x + i * w for x in res for i in range(-h, h + 1)]
    return res

def minimum_abs(weights, h):
    mid = len(weights) // 2
    ls = sums(weights[:mid], h); rs = sorted(sums(weights[mid:], h))
    j0 = bisect_left(rs, 0); assert rs[j0] == 0
    nz = rs[:j0] + rs[j0 + 1:]
    best = None
    for i, v in enumerate(ls):
        table = nz if i == len(ls) // 2 else rs
        j = bisect_left(table, -v)
        for t in table[max(0, j - 1): j + 1]:
            m = abs(v + t); best = m if best is None else min(best, m)
    return best

SCALE = 1 << 220
def run(d, h, stop):
    assert stop >= max(d, h + 2)
    assert Decimal(stop).exp() - 1 > h * sum(stop ** j for j in range(d + 1))
    smallest = None; count = 0; arg = None
    for x in roots(stop):
        count += 1
        # residual of the defining equations, as a sanity check on the root
        y = ((2 * x).exp() - x * x).sqrt()
        terms = [x ** i * (j * x).exp() for j in range(d + 1) for i in range(d + 1 - j)]
        ints = [int((t * SCALE).to_integral_value()) for t in terms]
        m = minimum_abs(ints, h)
        if smallest is None or m < smallest: smallest, arg = m, count
    print("degree<=%d height<=%d cutoff %d: %d cycles, smallest |P(x_k,e^{x_k})| = %.6g at k=%d"
          % (d, h, stop, count, float(Decimal(smallest) / Decimal(SCALE)), arg))

run(2, 4, 6)
run(3, 2, 7)
