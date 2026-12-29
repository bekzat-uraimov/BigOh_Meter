import math
import random


def make(n, R):
    side = math.isqrt(n)
    if n < 20:
        return [[[R.choice('XO') for _ in range(n)] for _ in range(n)]]
    return [[[R.choice('XOOO') for _ in range(side)] for _ in range(side)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
