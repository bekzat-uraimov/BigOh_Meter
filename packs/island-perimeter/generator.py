import math
import random


def make_side(n, R):
    return [[[int(R.random() < .7) for _ in range(n)] for _ in range(n)]]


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
