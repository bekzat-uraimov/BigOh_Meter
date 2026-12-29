import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    side = n + 1 if n < 20 else math.isqrt(n)
    c = 5 if n < 20 else side
    return [[[1] * k + [0] * (c - k) for k in ints(R, side, 0, c)], R.randint(1, side) if n < 20 else side // 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
