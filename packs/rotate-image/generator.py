import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def grid(R, m, n, lo, hi):
    return [ints(R, n, lo, hi) for _ in range(m)]


def make(n, R):
    side = math.isqrt(n)
    side = max(side, R.randint(1, 4)) if n < 20 else side
    return [grid(R, side, side, -1000, 1000)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
