import random
from collections import Counter


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    w = 5 if n < 20 else 10**4
    return [[ints(R, 2, -w, w) for _ in range(n)], R.randint(1, n) if n < 20 else n // 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def nearest(args, got, want):
    far = lambda points: sorted(x * x + y * y for x, y in points)
    return far(got) == far(want) and not Counter(map(tuple, got)) - Counter(map(tuple, args[0]))
