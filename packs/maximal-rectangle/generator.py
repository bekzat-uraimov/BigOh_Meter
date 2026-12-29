import math
import random


def make_side(n, R):
    return [[[R.choice('0111') if n < 6 else '1' for _ in range(n)] for _ in range(R.randint(1, 5) if n < 6 else n)]]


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
