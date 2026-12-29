import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def grid(R, m, n, lo, hi):
    return [ints(R, n, lo, hi) for _ in range(m)]


def make_side(n, R):
    c = R.randint(1, 4)
    return [grid(R, n, c, 0, 1), R.randrange(n), R.randrange(c), R.randint(0, 2)] if n < 6 else [[[0] * n for _ in range(n)], 0, 0, 1]


def make(n, R):
    return make_side(math.isqrt(n), R)


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make_side(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
