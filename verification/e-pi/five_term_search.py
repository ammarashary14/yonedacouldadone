#!/usr/bin/env python3
"""Certified exclusion of five-term relations of the shape found in section 30 of
research/working/two-partial-fields-at-the-fixed-base.md.

Section 30 (Codex): let X = (X1, X2) be positive real outputs and Z = (Z1, Z2) unit-circle
outputs, each pair algebraically independent over B = acl Q(pi, e^pi).  If the two closures
meet in B, a relation over B between them has at least five terms, and a five-term relation
has, after division by one term, the shape

    1 + X^a1 (c1 Z^b1 + conj(c1) Z^-b1) + X^a2 (c2 Z^b2 + conj(c2) Z^-b2) = 0

with a1, a2 of rank two and b1, b2 of rank two.  With Z_j = exp(i theta_j) this reads

    g0 + X^a1 (A1 cos(b1.theta) + B1 sin(b1.theta)) + X^a2 (A2 cos(b2.theta) + B2 sin(b2.theta)) = 0

with real g0, A1, B1, A2, B2 in B.

This script takes X1 = e^(pi^2), X2 = e^(1/pi), theta1 = e^pi, theta2 = pi*e^pi (the outputs of
the inputs pi^2, 1/pi, i*e^pi, i*pi*e^pi, all in B).  For every choice of a1, a2 with entries in
{-1, 0, 1} and rank two, and b1, b2 among (1,0), (0,1), (1,1), (1,-1) with b1 before b2, it
certifies that no relation of the displayed shape holds with g0, A1, B1, A2, B2 in
Z + Z*pi + Z*e^pi, not all zero, and all fifteen integer coefficients of absolute value at most
the printed height.  The certificate is the one of individual_errors.py: integer enclosures,
all-integer LLL, a check that the reduced rows generate the lattice, and the least Gram-Schmidt
squared length compared with H^2 (n + E^2), E the sum of the enclosure errors.

usage: python3 five_term_search.py [DIGITS]        (default 225)

Claude, November 26, 2026 (UTC).
"""
import sys
from fractions import Fraction
from math import isqrt

import search_relations as sr
import search_more as sm
from search_relations import ceil_div
from search_e_pi import bareiss_minors, lll_integral


def recip(x, scale):
    """Reciprocal of a positive interval."""
    return scale * scale // x[1], ceil_div(scale * scale, x[0])


def enclosures(scale):
    pi = sm._base_constant_interval("pi", scale)
    q = sr.constant_interval("e^pi", scale)
    x1 = sr.constant_interval("e^(pi^2)", scale)
    x2 = sr.constant_interval("e^(1/pi)", scale)
    c1, s1 = sm._cos_sin_interval(q[0], q[1], scale)
    t2 = (pi[0] * q[0] // scale, ceil_div(pi[1] * q[1], scale))
    c2, s2 = sm._cos_sin_interval(t2[0], t2[1], scale)
    mul = lambda u, v: sm._imul(u, v, scale)
    add = lambda u, v: (u[0] + v[0], u[1] + v[1])
    neg = lambda u: (-u[1], -u[0])
    cc, ss, sc, cs = mul(c1, c2), mul(s1, s2), mul(s1, c2), mul(c1, s2)
    trig = {(1, 0): (c1, s1), (0, 1): (c2, s2),
            (1, 1): (add(cc, neg(ss)), add(sc, cs)),          # cos(t1+t2), sin(t1+t2)
            (1, -1): (add(cc, ss), add(sc, neg(cs)))}          # cos(t1-t2), sin(t1-t2)
    one = (scale, scale)
    powers = {1: (x1, x2), -1: (recip(x1, scale), recip(x2, scale)), 0: (one, one)}
    monomial = {(i, j): mul(powers[i][0], powers[j][1]) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    return pi, q, one, trig, monomial, mul


def excluded_height(intervals, scale, digits):
    """Largest H such that no nonzero integer vector c with |c_i| <= H has sum c_i x_i = 0,
    for every choice of real numbers x_i in the given intervals (units of 1/scale)."""
    target = 10 ** digits
    values, errors = [], []
    for lo, hi in intervals:
        rounded = (2 * target * lo + scale) // (2 * scale)
        errors.append(Fraction(max(rounded * scale - target * lo, target * hi - rounded * scale), scale))
        values.append(rounded)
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
    E = sum(errors)
    ratio = minimum / (n + E * E)
    return isqrt((ratio.numerator - 1) // ratio.denominator), float(E)


def run(digits=225):
    scale = 10 ** (digits + 60)
    pi, q, one, trig, monomial, mul = enclosures(scale)
    b_list = [(1, 0), (0, 1), (1, 1), (1, -1)]
    a_list = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]
    results = []
    for bi in range(4):
        for bj in range(bi + 1, 4):
            b1, b2 = b_list[bi], b_list[bj]
            for a1 in a_list:
                for a2 in a_list:
                    if a1[0] * a2[1] - a1[1] * a2[0] == 0:
                        continue
                    shapes = [one]
                    for a, b in ((a1, b1), (a2, b2)):
                        shapes.append(mul(monomial[a], trig[b][0]))
                        shapes.append(mul(monomial[a], trig[b][1]))
                    intervals = [mul(m, g) for g in shapes for m in (one, pi, q)]
                    height, E = excluded_height(intervals, scale, digits)
                    results.append((height, a1, b1, a2, b2, E))
    results.sort()
    worst = results[0]
    print(f"five-term shapes tested: {len(results)}; unknowns per shape: 15; scale 10^{digits}")
    print(f"least excluded height: {worst[0]} at a1={worst[1]} b1={worst[2]} a2={worst[3]} b2={worst[4]} "
          f"(sum of enclosure errors {worst[5]:.3f})")
    print(f"largest excluded height: {results[-1][0]}; median: {results[len(results) // 2][0]}")
    return results


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 225)
