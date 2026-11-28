#!/usr/bin/env python3
"""Brute-force test of search_relations.monomial_enclosure.

For random integer boxes (each interval nonnegative or nonpositive, mixed signs allowed) and
random exponents, the enclosure must equal the least and greatest value of the monomial over
all integer points of the box.  For boxes with nonnegative intervals it must also equal the
pair of endpoint products that the scripts used before November 27, 2026.

usage: python3 test_monomial_enclosure.py [TRIALS]        (default 20000)

Claude, November 27, 2026 (UTC).
"""
import random
import sys
from itertools import product
from math import prod

import search_relations as sr


def run(trials=20000, seed=1):
    rng = random.Random(seed)
    tested = with_negative = 0
    while tested < trials:
        m = rng.randint(1, 4)
        intervals = []
        for _ in range(m):
            a = rng.randint(-50, 50)
            b = a + rng.randint(0, 5)
            if a < 0 < b:                       # keep the interval on one side of zero
                b = 0
            intervals.append((a, b))
        powers = [rng.randint(0, 4) for _ in range(m)]
        lo, hi = sr.monomial_enclosure(intervals, powers)
        values = [prod(x ** k for x, k in zip(point, powers))
                  for point in product(*[range(a, b + 1) for a, b in intervals])]
        assert (lo, hi) == (min(values), max(values)), (intervals, powers, lo, hi)
        if all(a >= 0 for a, _ in intervals):
            old = (prod(a ** k for (a, _), k in zip(intervals, powers)),
                   prod(b ** k for (_, b), k in zip(intervals, powers)))
            assert (lo, hi) == old, (intervals, powers)
        else:
            with_negative += 1
        tested += 1
    for bad in ([(-1, 1)], [(2, 1)]):
        try:
            sr.monomial_enclosure(bad, [1])
        except ValueError:
            pass
        else:
            raise AssertionError('an invalid interval was accepted')
    print(f"monomial_enclosure: {tested} boxes tested against brute force, "
          f"{with_negative} of them with a nonpositive interval; all agree")


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 20000)
