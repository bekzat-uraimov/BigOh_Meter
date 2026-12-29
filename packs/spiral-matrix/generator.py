import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def grid(R, m, n, lo, hi):
    return [ints(R, n, lo, hi) for _ in range(m)]


def make(n, R):
    side = math.isqrt(n)
    if side < 4:
        side, wide = R.randint(1, 5), R.randint(1, 5)
        return [grid(R, side, wide, -100, 100)]
    return [grid(R, side, side, -100, 100)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
