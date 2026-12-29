import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def grid(R, m, n, lo, hi):
    return [ints(R, n, lo, hi) for _ in range(m)]


def make(n, R):
    if n < 20:
        return [grid(R, min(n, 6), min(n, 6), 1, 2)]
    side = math.isqrt(n)
    return [[[1] * (side - 1) + [i + 1] for i in range(side)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
