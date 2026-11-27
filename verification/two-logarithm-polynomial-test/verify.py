"""Verify the finite claims in polynomial-values-at-the-two-logarithms.md.

Run with Python 3: python verification/two-logarithm-polynomial-test/verify.py
Only integer arithmetic is used. Coefficients are ordered first by total degree
k, then by increasing i in X**i * Y**(k-i). The restricted vectors start with
the coefficient of X**d - 1, followed by the coefficients of Q in Y*Q.
"""

import json
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent


def check(condition, message):
    if not condition:
        raise ValueError(message)


def logarithm(q, scale):
    """Outward integer enclosure in units of 1/scale for 2*atanh(1/q)."""
    lower = 0
    count = 0
    power = q
    while power <= 4 * scale:
        lower += 2 * scale // ((2 * count + 1) * power)
        count += 1
        power *= q * q
    # Each discarded fractional part is <1; the remaining scaled series is
    # < 2*scale / (power*(1-q**-2)) < 1 for q >= 2.
    return lower, lower + count + 1


def positive_product(left, right, scale):
    return left[0] * right[0] // scale, -(-left[1] * right[1] // scale)


def powers(interval, degree, scale):
    result = [(scale, scale)]
    for _ in range(degree):
        result.append(positive_product(result[-1], interval, scale))
    return result


def monomials(x, y, degree, scale):
    xs = powers(x, degree, scale)
    ys = powers(y, degree, scale)
    return [positive_product(xs[i], ys[k - i], scale)
            for k in range(degree + 1) for i in range(k + 1)]


def evaluate(coefficients, terms):
    check(len(coefficients) == len(terms), "incorrect coefficient count")
    lower = upper = 0
    for c, (a, b) in zip(coefficients, terms):
        check(type(c) is int, "noninteger coefficient")
        lower += min(c * a, c * b)
        upper += max(c * a, c * b)
    return lower, upper


def verify_witnesses():
    data = json.loads((DIRECTORY / "witnesses.json").read_text())
    check(set(map(int, data["one_point"])) == set(range(1, 16)), "one-point coverage")
    check(set(map(int, data["two_points"])) == {6, 8, 10}, "two-point coverage")
    for mode, levels in data.items():
        for key, coefficients in levels.items():
            d = int(key)
            bound = (d + 1) ** d
            check(0 < max(map(abs, coefficients)) <= bound, "coefficient height")
            # Sufficient precision for these supplied vectors, verified below.
            digits = d * d * len(str(bound)) // 3 + 100
            scale = 10 ** digits
            x, y = logarithm(3, scale), logarithm(2, scale)
            if mode == "one_point":
                values = [evaluate(coefficients, monomials(x, y, d, scale))]
                power = 3
            else:
                a, *tail = coefficients
                check(a != 0, "specialization at Y=0 must have full degree")
                values = []
                for argument in [x, (x[0] + y[0], x[1] + y[1])]:
                    x_d = powers(argument, d, scale)[d]
                    q_terms = monomials(argument, y, d - 1, scale)
                    terms = [(x_d[0] - scale, x_d[1] - scale)]
                    terms += [positive_product(y, term, scale) for term in q_terms]
                    values.append(evaluate([a] + tail, terms))
                power = 5
            for lower, upper in values:
                check(upper < 0 or lower > 0, "interval contains zero")
                magnitude = max(abs(lower), abs(upper))
                check(magnitude ** power * bound ** (d * d) < scale ** power,
                      "witness misses the required upper bound")
            if mode == "one_point" and d == 15:
                lower, upper = values[0]
                check(9377 * scale < lower * 10**1373 <= upper * 10**1373 < 9378 * scale,
                      "degree-15 enclosure")
            if mode == "two_points" and d == 10:
                for (lower, upper), ceiling in zip(values, (8427, 3645)):
                    check(0 < lower <= upper and upper * 10**216 < ceiling * scale,
                          "degree-10 restricted enclosure")
        print(f"{mode} passed for degrees {', '.join(levels)}")


def determinants(matrix):
    """Bareiss elimination; on a positive Gram matrix, all leading minors."""
    rows = [row[:] for row in matrix]
    sign = previous = 1
    values = []
    for j in range(len(rows)):
        if rows[j][j] == 0:
            k = next(i for i in range(j + 1, len(rows)) if rows[i][j])
            rows[j], rows[k] = rows[k], rows[j]
            sign = -sign
        pivot = rows[j][j]
        for i in range(j + 1, len(rows)):
            left = rows[i][j]
            for k in range(j + 1, len(rows)):
                value = rows[i][k] * pivot - left * rows[j][k]
                rows[i][k], remainder = divmod(value, previous)
                check(remainder == 0, "nonexact division")
        values.append(sign * pivot)
        previous = pivot
    return values


def verify_uniform_bound():
    basis = json.loads((DIRECTORY / "degree-10-basis.json").read_text())
    n, degree = 66, 10
    check(len(basis) == n and all(len(row) == n and all(type(v) is int for v in row)
                                 for row in basis), "basis shape")
    check(abs(determinants(basis)[-1]) == 1, "basis is not unimodular")
    scale = 10**990
    grid = scale * 10**45
    terms = monomials(logarithm(3, grid), logarithm(2, grid), degree, grid)
    rounded = []
    for lower, upper in terms:
        integer = scale * lower // grid
        check(scale * upper <= (integer + 1) * grid, "rounding interval too wide")
        rounded.append(integer)
    rows = [row + [sum(c * u for c, u in zip(row, rounded))] for row in basis]
    gram = [[sum(a * b for a, b in zip(left, right)) for right in rows] for left in rows]
    minors = [1] + determinants(gram)
    check(all(value > 0 for value in minors), "invalid Gram minors")
    shortest_squared = min(b // a for a, b in zip(minors, minors[1:]))
    height = 1_273_242_648_123
    threshold = n * height**2 + (n * height + 1)**2
    check(shortest_squared > threshold, "claimed uniform bound not certified")
    print(f"degree <= {degree}, height <= {height:,}: |P| > 10^-990")


if __name__ == "__main__":
    verify_witnesses()
    verify_uniform_bound()
