"""Check all height-one quadrics as polynomials, including reducible ones.

Evaluates the degree-23 Taylor enclosures using integer arithmetic. The
checked properties are separation throughout (0, 1/4] and absence of any
vanishing nonzero quadratic in (0, 1/8]. Run with Python assertions enabled.
"""
from functools import lru_cache
from itertools import product
from math import factorial

ORDER = 23
FACTORIAL = factorial(ORDER)


def monomial_jet(n):
    cosines = (1, 0, -1, 0)
    a, b = 1, 0
    for _ in range(n):
        a, b = a - b, a + b
    return (
        int(n == 0), int(n == 1), 1, cosines[n % 4],
        2 * int(n == 2), n, n * cosines[(n - 1) % 4],
        2**n, a, 1 if n == 0 else 2 ** (n - 1) * cosines[n % 4],
    )


def series_list():
    derivatives = [monomial_jet(n) for n in range(ORDER + 1)]
    result = []
    for coefficients in product((-1, 0, 1), repeat=10):
        if next((c for c in coefficients if c), 0) != 1:
            continue
        jet = [sum(c * v for c, v in zip(coefficients, values)) for values in derivatives]
        r = next(k for k, v in enumerate(jet) if v)
        result.append((r, tuple(jet[k] * (FACTORIAL // factorial(k)) for k in range(r, ORDER + 1))))
    return result


def visit(a, b, candidates, need_nonzero=False):
    """Visit [a/b,(a+1)/b] and discard candidates with certified sign."""
    @lru_cache(maxsize=None)
    def weights(r):
        m = ORDER - r
        lower = tuple(a**j * b ** (m - j) for j in range(m + 1))
        upper = tuple((a + 1)**j * b ** (m - j) for j in range(m + 1))
        # For n > ORDER, each monomial's nth derivative at zero is <= 3^n
        # in magnitude. Sum the 10 series tails by a geometric majorant of
        # ratio < 1/2, using t^(n-r) <= (1/4)^(n-r).
        tail = 20 * 3 ** (ORDER + 1) * b**m
        denominator = (ORDER + 1) * 4 ** (ORDER + 1 - r)
        return lower, upper, tail, denominator

    unresolved = []
    for r, series in candidates:
        lower, upper, tail, denominator = weights(r)
        lo = sum(v * (l if v >= 0 else u) for v, l, u in zip(series, lower, upper))
        if denominator * lo > tail:
            continue
        hi = sum(v * (u if v >= 0 else l) for v, l, u in zip(series, lower, upper))
        if denominator * hi >= -tail:
            unresolved.append((r, series))
    if len(unresolved) <= (0 if need_nonzero else 1):
        return 1
    assert b.bit_length() <= 50, 'Unresolved dyadic interval'
    return visit(2*a, 2*b, unresolved, need_nonzero) + visit(2*a+1, 2*b, unresolved, need_nonzero)


if __name__ == '__main__':
    series = series_list()
    assert len(series) == 29524
    leaves = visit(0, 4, series)
    near_zero = visit(0, 8, series, need_nonzero=True)
    print(f'{len(series)} signed representatives; {leaves} leaves certify separation on (0,1/4].')
    print(f'{near_zero} leaves certify that all these polynomials stay nonzero on (0,1/8].')
