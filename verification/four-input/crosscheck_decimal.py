"""Independent recomputation (Python decimal, standard library only) of the scaled monomials of a
four-input certificate; compares with the stored rounded integers.  The degree is read off the
monomial count."""
import itertools, sys
from decimal import Decimal, getcontext, ROUND_HALF_EVEN

PREC = 760
getcontext().prec = PREC

def pi_agm():
    a = Decimal(1); b = Decimal(1) / Decimal(2).sqrt(); t = Decimal(1) / 4; p = Decimal(1)
    for _ in range(14):
        an = (a + b) / 2
        b = (a * b).sqrt()
        t -= p * (a - an) ** 2
        a = an; p *= 2
    return (a + b) ** 2 / (4 * t)

def cbrt2():
    x = Decimal(2) ** (Decimal(1) / 3)      # library power as a start
    for _ in range(6):                        # Newton polish on x^3 = 2
        x = x - (x * x * x - 2) / (3 * x * x)
    return x

def dsin_cos(x):
    """Taylor series for sin and cos; x of moderate size."""
    eps = Decimal(10) ** (-(PREC - 5))
    s = Decimal(0); c = Decimal(0)
    term = Decimal(1); n = 0
    while True:
        if n % 2 == 0:
            c += term if (n // 2) % 2 == 0 else -term
        else:
            s += term if (n // 2) % 2 == 0 else -term
        n += 1
        term = term * x / n
        if abs(term) < eps and n > 2 * abs(x):
            break
    return s, c

path = sys.argv[1]
with open(path) as f:
    count, bits = map(int, f.readline().split())
    rows = [tuple(int(v) for v in line.split()) for line in f if line.strip()]
from math import comb
degree = next(d for d in range(1, 12) if comb(d + 4, 4) == count)
assert len(rows) == count
pi = pi_agm()
theta = cbrt2(); theta2 = theta * theta
assert abs(theta ** 3 - 2) < Decimal(10) ** (-(PREC - 10))
two = Decimal(2) ** bits
worst = Decimal(0)
i = 0
for a, b, u, v in itertools.product(range(degree + 1), repeat=4):
    if a + b + u + v > degree:
        continue
    t = u * theta + v * theta2
    arg = pi * t
    amp = (arg + pi * b).exp() * pi ** a
    s, c = dsin_cos(arg)
    for val, stored in ((amp * c, rows[i][0]), (amp * s, rows[i][1])):
        d = abs(val * two - stored)
        worst = max(worst, d)
        assert d < Decimal("0.5000001"), (a, b, u, v, d)
    i += 1
assert i == count
print("degree %d, scale 2^%d: %d monomials, %d integers, all within 1/2 of the recomputed values; largest distance %.6f"
      % (degree, bits, count, 2 * count, worst))
