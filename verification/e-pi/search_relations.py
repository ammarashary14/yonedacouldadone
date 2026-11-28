#!/usr/bin/env python3
"""Certify finite polynomial-relation exclusions for the constants in README.md.

Run with NAME DEGREE DIGITS, e.g. 'pi+e^(pi^2)' 8 675. Uses integer
intervals for the analytic inputs and exact Gram minors for the lattice.
"""
import sys
from fractions import Fraction
from itertools import product
from math import isqrt, prod

from search_e_pi import bareiss_minors, lll_integral


def ceil_div(a, b):
    return -((-a) // b)


def arc_series(x, scale, alternating):
    """Scaled enclosure for atan(1/x) or atanh(1/x), with x >= 2."""
    lower = upper = 0
    power = x
    j = 0
    while (denominator := (2 * j + 1) * power) <= scale:
        lo = scale // denominator
        hi = ceil_div(scale, denominator)
        if alternating and j % 2:
            lower -= hi
            upper -= lo
        else:
            lower += lo
            upper += hi
        power *= x * x
        j += 1
    if alternating:
        # The first omitted term bounds the alternating remainder.
        return (lower - 1, upper) if j % 2 else (lower, upper + 1)
    # Positive omitted terms decrease by a factor of at least x^2.
    tail = ceil_div(scale * x * x, denominator * (x * x - 1))
    return lower, upper + tail


def exp_interval(arg, scale):
    """At each step enclose both the Taylor term and the partial sum."""
    x_lo, x_hi = arg
    if not 0 <= x_lo <= x_hi:
        raise ValueError("expected nonnegative exponential argument")
    lo = hi = total_lo = total_hi = scale
    j = 0
    while True:
        j += 1
        lo = lo * x_lo // (scale * j)
        hi = ceil_div(hi * x_hi, scale * j)
        total_lo += lo
        total_hi += hi
        if hi <= 1 and (j + 1) * scale > x_hi:
            # Subsequent term ratios are at most x_hi / ((j+1)*scale).
            tail = ceil_div(hi * x_hi, (j + 1) * scale - x_hi)
            return total_lo, total_hi + tail


def constant_interval(name, scale):
    if name in ('pi', 'e^(pi^2)'):
        a, b = arc_series(5, scale, True)
        c, d = arc_series(239, scale, True)
        lo, hi = 16 * a - 4 * d, 16 * b - 4 * c
        if name == 'pi':
            return lo, hi
        return exp_interval((lo * lo // scale, ceil_div(hi * hi, scale)), scale)
    if name in ('ln2', 'ln3'):
        lo, hi = arc_series(3 if name == 'ln2' else 2, scale, False)
        return 2 * lo, 2 * hi
    if name in ('e', 'e^e'):
        e = exp_interval((scale, scale), scale)
        return e if name == 'e' else exp_interval(e, scale)
    raise ValueError('unknown constant ' + name)


def monomial_enclosure(intervals, powers):
    """Integer endpoints lo <= hi enclosing prod(x_i ** k_i) for x_i in intervals[i].

    Added November 27, 2026 (Claude).  Until then the endpoints were taken as
    prod(lo_i ** k_i) and prod(hi_i ** k_i), which encloses the product only when
    every interval is nonnegative.  Two constants of search_more.py are negative
    (cos(pi^2) and cos(pi*e^pi)).  For nonnegative intervals the result is the
    same pair of integers as before.  An interval containing zero is rejected.
    """
    lo = hi = 1
    for (a, b), k in zip(intervals, powers):
        if k == 0:
            continue
        if a > b:
            raise ValueError('interval endpoints out of order')
        if a >= 0:
            p_lo, p_hi = a ** k, b ** k
        elif b <= 0:
            p_lo, p_hi = (-b) ** k, (-a) ** k
            if k % 2:
                p_lo, p_hi = -p_hi, -p_lo
        else:
            raise ValueError('interval contains zero')
        corners = (lo * p_lo, lo * p_hi, hi * p_lo, hi * p_hi)
        lo, hi = min(corners), max(corners)
    return lo, hi


def monomial_column(names, degree, digits):
    # Extra working precision is an efficiency choice. Certification depends
    # only on the endpoint checks below, including after taking every power.
    scale = 10 ** (digits + 40 + 6 * degree)
    target = 10 ** digits
    intervals = [constant_interval(name, scale) for name in names]
    values = []
    error_twice = 1
    for powers in product(range(degree + 1), repeat=len(names)):
        if sum(powers) > degree:
            continue
        den = scale ** sum(powers)
        lo, hi = monomial_enclosure(intervals, powers)
        lo, hi = target * lo, target * hi
        rounded = (2 * lo + den) // (2 * den)
        error = max(rounded * den - lo, hi - rounded * den)
        if error > den:
            raise ArithmeticError('monomial enclosure too wide to certify')
        if 2 * error > den:
            error_twice = 2
        values.append(rounded)
    return values, error_twice


def run(names, degree, digits):
    if not names or degree < 0 or digits < 1:
        raise ValueError('expected constants, a nonnegative degree and positive digits')
    values, error_twice = monomial_column(names, degree, digits)
    n = len(values)
    basis = [[int(i == j) for j in range(n)] + [v] for i, v in enumerate(values)]
    lll_integral(basis)
    if any(row[-1] != sum(c * v for c, v in zip(row[:-1], values)) for row in basis):
        raise ArithmeticError('reduced row is outside the original lattice')
    gram = [[sum(x * y for x, y in zip(a, b)) for b in basis] for a in basis]
    minors = [1] + bareiss_minors(gram)
    # The original Gram matrix is I + v v^T. The Gram determinant of an
    # integral sublattice is its index squared times the original determinant.
    if min(minors) <= 0 or minors[-1] != 1 + sum(v * v for v in values):
        raise ArithmeticError('reduced rows do not generate the full lattice')
    minimum = min(Fraction(b, a) for a, b in zip(minors, minors[1:]))
    # A relation would yield squared norm <= H^2 (n + (n*error_twice/2)^2).
    threshold = 4 * minimum / (4 * n + (n * error_twice) ** 2)
    height = isqrt((threshold.numerator - 1) // threshold.denominator)
    print(f"{'+'.join(names)}: degree <= {degree}, {n} monomials, scale 10^{digits}, "
          f"rounding error <= {error_twice}/2; excluded coefficient height <= {height}")
    return height


if __name__ == '__main__':
    run(sys.argv[1].split('+'), int(sys.argv[2]), int(sys.argv[3]))
