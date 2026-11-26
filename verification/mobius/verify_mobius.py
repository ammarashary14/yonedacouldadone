"""Exact certificate for D=2, |c|=1,...,1000 in the two exponential equations.

Run with standard Python 3. All intervals have rational endpoints.
"""
from fractions import Fraction as F
from math import factorial, isqrt

LIMIT = 1000
SCALE = 10**24


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def outward(low, high):
    return F(floor(low * SCALE), SCALE), F(ceil(high * SCALE), SCALE)


def atan_reciprocal(k):
    # Two adjacent Taylor partial sums enclose atan(1/k).
    total = sum(F((-1)**j, (2*j+1) * k**(2*j+1)) for j in range(24))
    return total, total + F(1, 49*k**49)


a0, a1 = atan_reciprocal(5)
b0, b1 = atan_reciprocal(239)
p0, p1 = outward(16*a0-4*b1, 16*a1-4*b0)  # Machin's pi formula
root = isqrt(2 * SCALE**2)
s0, s1 = F(root, SCALE), F(root+1, SCALE)
assert 3 < p0 < p1 and 1 < s0 < s1 < F(3, 2)


def tail_cutoff(c):
    # For n>0 and a root, delta=atan(c/(2*pi*n))/pi, m=sqrt(2)*n-delta,
    # and q=2*n*n-m*m is an integer. Use |atan t-t|<=|t|^3/3.
    # Thus |q-c*sqrt(2)/pi^2| <= (|c|^3/648+c^2/324)/n^2.
    lo, hi = c * s0 / p1**2, c * s1 / p0**2  # c>0; distance is sign-invariant
    below = floor(lo)
    assert floor(hi) == below
    gap = min(lo - below, below + 1 - hi)
    assert gap > 0
    ratio = (F(c**3, 648) + F(c*c, 324)) / gap
    return isqrt(floor(ratio))


tail = max(tail_cutoff(c) for c in range(1, LIMIT+1))


def trig_bounds(x, power):
    # Power 0 gives cos, power 1 sin. At positive x<=1.58,
    # truncations ending at term j=9 and j=10 bracket the function.
    assert 0 <= x < F(158,100)
    low = sum((-1)**j * x**(2*j + power) / factorial(2*j + power)
              for j in range(10))
    return low, low + x**(20 + power) / factorial(20 + power)


def bracket_c(n, m, q):
    # |delta|=|2*n^2-m^2|/(sqrt(2)*n+m), theta=pi*|delta|.
    t0, t1 = outward(p0 * abs(q)/(s1*n + m), p1 * abs(q)/(s0*n + m))
    # Use signed Taylor brackets at rational endpoints. On the actual interval
    # sin increases and cos decreases so long as t1<pi/2.
    assert t1 < p0/2
    sinlo = trig_bounds(t0, 1)[0]
    sinhi = trig_bounds(t1, 1)[1]
    coslo = trig_bounds(t1, 0)[0]
    coshi = trig_bounds(t0, 0)[1]
    assert sinlo > 0 and coslo > 0
    return outward(2*p0*n*sinlo/coshi, 2*p1*n*sinhi/coslo)


compared = 0
nearest_gap = None
min_n = None
for n in range(1, tail+1):
    # n<0 is equivalent by conjugation. Since |delta|<1/2, m is unique.
    j = isqrt(2*n*n)
    m = j + int(8*n*n > (2*j+1)**2)
    q = 2*n*n - m*m
    # Any candidate with |c|<=LIMIT satisfies |q|<=sqrt(2)*LIMIT/pi^2+1/4.
    if abs(q) > s1*LIMIT/p0**2 + F(1,4):
        continue
    lo, hi = bracket_c(n, m, q)
    if lo > LIMIT:
        continue
    assert max(1, ceil(lo)) > min(LIMIT, floor(hi)), (n, m, lo, hi)
    compared += 1
    gap = min((lo - floor(lo)) if floor(lo)>=1 else F(1),
              (ceil(hi)-hi) if ceil(hi)<=LIMIT else F(1))
    if nearest_gap is None or gap < nearest_gap:
        nearest_gap = gap
        min_n = n
print(f"PASS all 2*{LIMIT} nonzero c, all n; global finite cutoff {tail}")
print(f"{compared} n had implied |c| <= {LIMIT} after interval bounding")
print(f"smallest certified distance from an allowed integer exceeds {floor(nearest_gap*10**9)}/10^9 at n={min_n}")
