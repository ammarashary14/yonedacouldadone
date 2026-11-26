#!/usr/bin/env python3
"""Certified search for relations in Gel'fond pairs on several branches of the logarithm.

For a = 2 and an integer c >= 0 put

    x = log 2 + c*i*pi          (a logarithm of 2*(-1)^c)
    U = exp(i*x) = 2^i * exp(-c*pi).

Schanuel's conjecture for the inputs (x, i*x) says that x and U are algebraically
independent.  This script excludes every relation

    P(x, U) = 0,   P in Z[i][X, Y] nonzero, total degree <= DEGREE,
                   real and imaginary parts of all coefficients of absolute value <= H,

for the H it prints.  (See research/working/review-and-second-attempt.md, Section 1:
for real a > 0 at most one branch c >= 0 can carry such a relation.)

usage: python3 search_branches.py C DEGREE DIGITS        e.g.  1 6 420

Method.  Complex interval arithmetic with integer endpoints encloses every monomial
x^j U^k.  Each monomial v gives two lattice rows, for the unknowns Re and Im of its
coefficient:  (e, p, r) and (e', -r, p), where p + i r is the rounded value of
10^DIGITS * v.  The lattice has rank 2n in Z^(2n+2).  As in README.md, the reduced
basis is checked to generate the same lattice (membership of every row, and Gram
determinant (1 + sum(p^2 + r^2))^2), and the exact Gram-Schmidt lengths bound the
shortest vector from below.  A relation of height H would give a nonzero lattice
vector of squared norm at most 2nH^2 + 2(n*H*E)^2, where E/2 bounds the rounding
error of each real and imaginary part.

Claude, November 26, 2026 (UTC).
"""
import sys
from fractions import Fraction
from math import isqrt

import search_relations as sr
import search_more as sm
from search_relations import ceil_div, exp_interval
from search_e_pi import bareiss_minors, lll_integral


def imul(a, b):
    """Exact product of two real intervals given as (lo, hi) integer pairs."""
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(c), max(c)


def cmul(z, w, scale):
    """Product of complex intervals z = (re_lo, re_hi, im_lo, im_hi), rounded outward."""
    a, b = (z[0], z[1]), (z[2], z[3])
    c, d = (w[0], w[1]), (w[2], w[3])
    ac, bd, ad, bc = imul(a, c), imul(b, d), imul(a, d), imul(b, c)
    return ((ac[0] - bd[1]) // scale, ceil_div(ac[1] - bd[0], scale),
            (ad[0] + bc[0]) // scale, ceil_div(ad[1] + bc[1], scale))


def sin_point(x, scale):
    """Enclosure of scale*sin(x/scale) for an exact scaled point 0 <= x < 2*scale."""
    if not 0 <= x < 2 * scale:
        raise ValueError("sin_point expects 0 <= x < 2")
    lo = hi = x
    lower = upper = x
    x2 = x * x
    s2 = scale * scale
    j = 0
    while True:
        j += 1
        d = s2 * (2 * j) * (2 * j + 1)
        lo = lo * x2 // d
        hi = ceil_div(hi * x2, d)
        if j % 2:
            lower -= hi
            upper -= lo
        else:
            lower += lo
            upper += hi
        # terms decrease from the start: x^2 < 4 <= 2j(2j+1)
        if hi <= 1:
            return lower - 1, upper + 1


def constants(c, scale):
    l2 = sr.constant_interval('ln2', scale)
    pi = sr.constant_interval('pi', scale)
    cos_l = sm.cos_interval(l2, scale)
    # sin is increasing on [0, pi/2] and log 2 < 1
    sin_l = (sin_point(l2[0], scale)[0], sin_point(l2[1], scale)[1])
    if not (0 < cos_l[0] and 0 < sin_l[0]):
        raise ArithmeticError("unexpected sign")
    x = (l2[0], l2[1], c * pi[0], c * pi[1])
    if c == 0:
        u = (cos_l[0], cos_l[1], sin_l[0], sin_l[1])
    else:
        e_lo, e_hi = exp_interval((c * pi[0], c * pi[1]), scale)      # exp(c*pi)
        inv = (scale * scale // e_hi, ceil_div(scale * scale, e_lo))  # exp(-c*pi)
        u = (inv[0] * cos_l[0] // scale, ceil_div(inv[1] * cos_l[1], scale),
             inv[0] * sin_l[0] // scale, ceil_div(inv[1] * sin_l[1], scale))
    return x, u


def monomials(c, degree, digits):
    scale = 10 ** (digits + 60 + 8 * degree)
    target = 10 ** digits
    x, u = constants(c, scale)
    one = (scale, scale, 0, 0)
    xp = [one]
    up = [one]
    for _ in range(degree):
        xp.append(cmul(xp[-1], x, scale))
        up.append(cmul(up[-1], u, scale))
    values = []
    error_twice = 1
    exps = [(j, k) for j in range(degree + 1) for k in range(degree + 1 - j)]
    for j, k in exps:
        m = cmul(xp[j], up[k], scale)
        parts = []
        for lo, hi in ((m[0], m[1]), (m[2], m[3])):
            rounded = (2 * lo * target + scale) // (2 * scale)
            error = max(rounded * scale - lo * target, hi * target - rounded * scale)
            if error > scale:
                raise ArithmeticError("monomial enclosure too wide to certify")
            if 2 * error > scale:
                error_twice = 2
            parts.append(rounded)
        values.append(tuple(parts))
    return exps, values, error_twice


def run(c, degree, digits):
    exps, values, error_twice = monomials(c, degree, digits)
    n = len(values)
    basis = []
    for i, (p, r) in enumerate(values):
        row = [0] * (2 * n)
        row[i] = 1
        basis.append(row + [p, r])
        row = [0] * (2 * n)
        row[n + i] = 1
        basis.append(row + [-r, p])
    lll_integral(basis)
    for row in basis:
        re = sum(row[i] * values[i][0] - row[n + i] * values[i][1] for i in range(n))
        im = sum(row[i] * values[i][1] + row[n + i] * values[i][0] for i in range(n))
        if (row[-2], row[-1]) != (re, im):
            raise ArithmeticError("reduced row is outside the original lattice")
    gram = [[sum(a * b for a, b in zip(u, v)) for v in basis] for u in basis]
    minors = [1] + bareiss_minors(gram)
    expected = (1 + sum(p * p + r * r for p, r in values)) ** 2
    if min(minors) <= 0 or minors[-1] != expected:
        raise ArithmeticError("reduced rows do not generate the full lattice")
    minimum = min(Fraction(b, a) for a, b in zip(minors, minors[1:]))
    # relation of height H: squared norm <= 2n H^2 + 2 (n H error_twice)^2
    threshold = minimum / (2 * n + 2 * (n * error_twice) ** 2)
    height = isqrt((threshold.numerator - 1) // threshold.denominator)
    print(f"branch c={c}: x = log2 + {c}*i*pi, U = exp(i x); degree <= {degree}, {n} monomials, "
          f"scale 10^{digits}, rounding error <= {error_twice}/2 per part; "
          f"excluded Gaussian-integer coefficient height <= {height}")
    return height


if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
