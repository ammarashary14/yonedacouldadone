#!/usr/bin/env python3
"""Least denominator of a rational number inside the certified enclosure of a ratio.

usage: python3 ratio_denominators.py [DIGITS]        (default 800)

For the two fixed points z_0, z_1 of exp (see README.md, tenth batch) the script encloses
Re z_1 / Re z_0 and Im z_1 / Im z_0 at scale 10^DIGITS and computes, by the continued-fraction
(Stern-Brocot) descent, the fraction of least denominator in each closed interval.  Every
rational number in the interval has at least that denominator, so the ratio is not a rational
number with a smaller one.  Exact rational arithmetic; the enclosures are those of search_more.py.

Claude, November 26, 2026 (UTC).  Codex obtained the bound 10^350 by a different test.
"""
import sys
from fractions import Fraction

import search_more as sm


def simplest_between(lo, hi):
    """The fraction of least denominator in the closed interval [lo, hi], 0 < lo < hi."""
    p0, q0, p1, q1 = 0, 1, 1, 0
    while True:
        floor = lo.numerator // lo.denominator
        if lo == floor:
            a = floor
            break
        if floor + 1 <= hi:
            a = floor + 1
            break
        p0, q0, p1, q1 = p1, q1, floor * p1 + p0, floor * q1 + q0
        lo, hi = 1 / (hi - floor), 1 / (lo - floor)
    return Fraction(a * p1 + p0, a * q1 + q0)


def run(digits):
    scale = 10 ** digits
    (x0l, x0h), (y0l, y0h) = sm.fixed_point_interval(0, scale)
    (x1l, x1h), (y1l, y1h) = sm.fixed_point_interval(1, scale)
    for name, lo, hi in (("Re z1 / Re z0", Fraction(x1l, x0h), Fraction(x1h, x0l)),
                         ("Im z1 / Im z0", Fraction(y1l, y0h), Fraction(y1h, y0l))):
        assert 0 < lo < hi
        best = simplest_between(lo, hi)
        assert lo <= best <= hi
        print(f"{name} = {float(lo):.12f}...: every rational in the enclosure has a denominator "
              f"of at least {len(str(best.denominator))} digits")


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 800)
