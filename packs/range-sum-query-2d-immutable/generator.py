import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def grid(R, m, n, lo, hi):
    return [ints(R, n, lo, hi) for _ in range(m)]


def make(n, R):
    side, q = n if n < 20 else math.isqrt(n), []
    for _ in range(n):
        a, b = sorted([R.randrange(side), R.randrange(side)])
        c, d = sorted([R.randrange(side), R.randrange(side)])
        q.append([a, c, b, d])
    return [["NumMatrix"] + ["sumRegion"] * n, [[grid(R, side, side, -9, 9)]] + q]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
