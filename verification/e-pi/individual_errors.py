#!/usr/bin/env python3
"""Stronger exclusions from the same lattice certificate, using individual rounding errors.

usage: python3 individual_errors.py NAME DEGREE DIGITS      (same arguments as search_more.py)

search_relations.py bounds the error of every scaled monomial by 1/2 (or 1), so a relation of
coefficient height H gives a lattice vector of squared norm at most H^2 (n + (n/2)^2).
Here the exact enclosure errors e_i are kept: with E = sum_i e_i the last coordinate of that
vector is at most H*E in absolute value (the exact combination of the monomials vanishes), so
the squared norm is at most H^2 (n + E^2).  Every integer H with H^2 (n + E^2) below the least
Gram-Schmidt squared length of the reduced basis is excluded.  The method was proposed by Codex
(audit log, November 26, 2026); this script reproduces it for any row of README.md.

Claude, November 26, 2026 (UTC).
"""
import sys
from fractions import Fraction
from itertools import product
from math import isqrt, prod

import search_relations as sr
import search_more  # noqa: F401  (registers the additional constants)
from search_e_pi import bareiss_minors, lll_integral


def run(names, degree, digits):
    scale = 10 ** (digits + 40 + 6 * degree)          # as in search_relations.monomial_column
    target = 10 ** digits
    intervals = [sr.constant_interval(name, scale) for name in names]
    values, errors = [], []
    for powers in product(range(degree + 1), repeat=len(names)):
        if sum(powers) > degree:
            continue
        den = scale ** sum(powers)
        # sign-aware enclosure (November 27, 2026); see search_relations.monomial_enclosure
        lo, hi = sr.monomial_enclosure(intervals, powers)
        lo, hi = target * lo, target * hi
        rounded = (2 * lo + den) // (2 * den)
        errors.append(Fraction(max(rounded * den - lo, hi - rounded * den), den))
        values.append(rounded)
    uniform_values, error_twice = sr.monomial_column(names, degree, digits)
    assert values == uniform_values
    n = len(values)
    basis = [[int(i == j) for j in range(n)] + [v] for i, v in enumerate(values)]
    lll_integral(basis)
    if any(row[-1] != sum(c * v for c, v in zip(row[:-1], values)) for row in basis):
        raise ArithmeticError('reduced row is outside the original lattice')
    gram = [[sum(x * y for x, y in zip(a, b)) for b in basis] for a in basis]
    minors = [1] + bareiss_minors(gram)
    if min(minors) <= 0 or minors[-1] != 1 + sum(v * v for v in values):
        raise ArithmeticError('reduced rows do not generate the full lattice')
    minimum = min(Fraction(b, a) for a, b in zip(minors, minors[1:]))

    def largest(bound):                                # largest integer H with H^2 * bound < minimum
        ratio = minimum / bound
        return isqrt((ratio.numerator - 1) // ratio.denominator)

    E = sum(errors)
    uniform = largest(Fraction(4 * n + (n * error_twice) ** 2, 4))
    individual = largest(n + E * E)
    print(f"{'+'.join(names)}: degree <= {degree}, {n} monomials, scale 10^{digits}; "
          f"sum of enclosure errors E <= {float(E):.6f} (uniform bound {n * error_twice / 2}); "
          f"excluded height: uniform {uniform}, individual {individual}")
    return uniform, individual


if __name__ == '__main__':
    run(sys.argv[1].split('+'), int(sys.argv[2]), int(sys.argv[3]))
