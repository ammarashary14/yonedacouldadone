"""Independent exact-integer verification given a transform and scaled interval data."""
from math import isqrt
import sys


def read_matrix(path):
    with open(path, encoding="ascii") as f:
        count, bits = map(int, f.readline().split())
        rows = [[int(v) for v in line.split()] for line in f if line.strip()]
    assert len(rows) == count
    return count, bits, rows


def bareiss(a):
    a = [row[:] for row in a]
    sign = 1
    prev = 1
    for k in range(len(a)):
        if a[k][k] == 0:
            candidate = next(i for i in range(k + 1, len(a)) if a[i][k])
            a[k], a[candidate] = a[candidate], a[k]
            sign = -sign
        d = a[k][k]
        yield sign * d
        for i in range(k + 1, len(a)):
            aik = a[i][k]
            for j in range(k + 1, len(a)):
                num = d * a[i][j] - aik * a[k][j]
                val, rem = divmod(num, prev)
                assert rem == 0
                a[i][j] = val
        prev = d


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


n, scale, trans = read_matrix(sys.argv[1])
n2, scale2, data = read_matrix(sys.argv[2])
assert (n, scale) == (n2, scale2)
assert all(len(row) == n for row in trans)
assert all(len(row) == 2 for row in data)
assert abs(list(bareiss(trans))[-1]) == 1
re, im = zip(*data)
basis = [z + [dot(z, re), dot(z, im)] for z in trans]
gram = [[dot(z, w) for w in basis] for z in basis]
dets = [1, *bareiss(gram)]
assert min(dets) > 0
h = min(isqrt((2 * b - 1) // (n * (n + 2) * a)) for a, b in zip(dets, dets[1:]))
print("monomials", n, "scale", scale, "certified height", h)
