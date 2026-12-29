import math
import random


def make(n, R):
    side = n if n < 6 else math.isqrt(n)
    return [[[R.choice([0, 1] if n < 6 else [0, 1, 1, 1]) for _ in range(side)] for _ in range(side)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
