import math
import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def grid(R, m, n, lo, hi):
    return [ints(R, n, lo, hi) for _ in range(m)]


def make_side(n, R):
    return [grid(R, n, R.randint(1, 4) if n < 6 else n, 1, 9 if n < 6 else 10**6)]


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
