import math
import random


def make_side(n, R):
    return [[[3 * i + 2 * j + (i * j) % 2 for j in range(n)] for i in range(n)], R.randint(1, n * n) if n < 6 else n * n // 2]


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
