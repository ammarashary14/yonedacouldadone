"""Verify the one-input height-one quadratic test on (0, 1/4).

Run with Python 3 and assertions enabled. Only integer arithmetic is used.
Outputs include the number of distinct positive roots and the number of
irreducible rational factors attaining them.

Polynomials in (T, Y, Z) of total degree <=2 are stored with coefficients
in this order: 1, T, Y, Z, T², TY, TZ, Y², YZ, Z². The substitution is
(T, Y, Z) = (t, exp(t), cos(t)).
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import factorial


ORDER = 24
ALPHABET = (-1, 0, 1)
MONOMIAL_PAIRS = tuple(combinations_with_replacement(range(4), 2))


def normalize_sign(coefficients):
    first = next((c for c in coefficients if c), 0)
    return tuple(-c for c in coefficients) if first < 0 else tuple(coefficients)


def reducible_quadrics():
    # Gauss's lemma gives primitive integral linear factors for a reducible
    # quadric of height one. If a factor has |a_i|>1, the coefficient of the
    # squared variable in the homogenization forces b_i=0 in the other factor.
    # Then the coefficient a_i*b_j for any b_j != 0 is too large.
    factors = [
        row for row in product(ALPHABET, repeat=4)
        if any(row[1:]) and row == normalize_sign(row)
    ]
    reducible = set()
    for a, b in combinations_with_replacement(factors, 2):
        coefficients = [
            a[i] * b[j] + (a[j] * b[i] if i != j else 0)
            for i, j in MONOMIAL_PAIRS
        ]
        if max(map(abs, coefficients)) <= 1:
            reducible.add(normalize_sign(coefficients))
    return reducible


def monomial_derivatives(n):
    cosine = (1, 0, -1, 0)
    # Re((1+i)^n); the eighth power is 16.
    mixed = (1, 1, 0, -2, -4, -4, 0, 8)[n % 8] * 16 ** (n // 8)
    cosine_squared = 1 if n == 0 else 2 ** (n - 1) * cosine[n % 4]
    return (
        int(n == 0), int(n == 1), 1, cosine[n % 4],
        2 * int(n == 2), n, n * cosine[(n - 1) % 4],
        2 ** n, mixed, cosine_squared,
    )


def enumerate_series():
    excluded = reducible_quadrics()
    jets = [monomial_derivatives(n) for n in range(ORDER + 1)]
    scales = [factorial(ORDER) // factorial(n) for n in range(ORDER + 1)]
    series = []
    total = 0
    for coefficients in product(ALPHABET, repeat=10):
        if not any(coefficients) or coefficients != normalize_sign(coefficients):
            continue
        total += 1
        if coefficients in excluded:
            continue
        values = [sum(a * b for a, b in zip(coefficients, row)) for row in jets]
        order_at_zero = next(k for k, value in enumerate(values) if value)
        # Divide out t^order_at_zero. Store ORDER! times the Taylor coefficients.
        scaled = tuple(values[k] * scales[k] for k in range(order_at_zero, ORDER + 1))
        series.append((order_at_zero, scaled))
    return total, len(excluded), series


def interval_bounds(left_index, denominator, order_at_zero, derivative):
    # The interval is [a/b, (a+1)/b]. After scaling by ORDER! * b^degree,
    # the truncated series has integer bounds. The tail is bounded separately.
    degree = ORDER - order_at_zero - derivative
    lower = tuple(left_index ** j * denominator ** (degree - j) for j in range(degree + 1))
    upper = tuple((left_index + 1) ** j * denominator ** (degree - j) for j in range(degree + 1))
    # From the explicit jets, |f^(n)(0)| <= 16 * 2^n for n > ORDER.
    # At 0<=t<=1/4, the tail after division by t^r is at most
    # 32*4^r / (2^(ORDER+1)*(ORDER+1)!). Differentiating costs at most
    # an additional factor of 4*(ORDER+2), by summing the same series with
    # each term multiplied by at most 4*n at t=1/4.
    extra = 4 * (ORDER + 2) if derivative else 1
    tail = 32 * 4 ** order_at_zero * extra * denominator ** degree
    divisor = 2 ** (ORDER + 1) * (ORDER + 1)
    return lower, upper, tail, divisor


def certified_sign(coefficients, bounds):
    lower, upper, tail, divisor = bounds
    lower_sum = sum(c * (lo if c >= 0 else hi) for c, lo, hi in zip(coefficients, lower, upper))
    if lower_sum * divisor > tail:
        return 1
    upper_sum = sum(c * (hi if c >= 0 else lo) for c, lo, hi in zip(coefficients, lower, upper))
    return -1 if upper_sum * divisor < -tail else 0


def verify():
    total, reducible, series = enumerate_series()
    nodes = Counter()
    roots = []

    def visit(left_index, denominator, candidates, depth):
        assert depth <= 80, "Subdivision failed to separate candidates"
        nodes[depth] += 1

        @lru_cache(maxsize=None)
        def bounds(order_at_zero, derivative):
            return interval_bounds(left_index, denominator, order_at_zero, derivative)

        possible = []
        for index in candidates:
            order_at_zero, coefficients = series[index]
            if not certified_sign(coefficients, bounds(order_at_zero, 0)):
                possible.append(index)
        if not possible:
            return
        if len(possible) == 1:
            index = possible[0]
            order_at_zero, coefficients = series[index]
            derivative = tuple(j * c for j, c in enumerate(coefficients) if j)
            if certified_sign(derivative, bounds(order_at_zero, 1)):
                lower, upper, tail, divisor = bounds(order_at_zero, 0)
                left_sign = certified_sign(coefficients, (lower, lower, tail, divisor))
                right_sign = certified_sign(coefficients, (upper, upper, tail, divisor))
                assert left_sign and right_sign, "Unresolved endpoint"
                if left_sign != right_sign:
                    roots.append(index)
                return
        visit(2 * left_index, 2 * denominator, possible, depth + 1)
        visit(2 * left_index + 1, 2 * denominator, possible, depth + 1)

    visit(0, 4, range(len(series)), 0)
    assert (total, reducible, len(series)) == (29524, 420, 29104)
    assert (sum(nodes.values()), max(nodes), len(roots), len(set(roots))) == (1227, 22, 372, 372)
    print(f"{total} polynomials up to sign, {reducible} reducible quadrics, {len(series)} retained.")
    print(f"{sum(nodes.values())} subdivision nodes, maximum depth {max(nodes)}.")
    print(f"{len(roots)} distinct simple positive roots among {len(set(roots))} distinct factors.")
    print("No two distinct retained factors vanish at the same input in (0, 1/4).")


if __name__ == "__main__":
    verify()
