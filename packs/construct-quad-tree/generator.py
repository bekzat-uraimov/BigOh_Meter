import math
import random


def grid01(R, side):
    return [[R.choice([0, 1, 1, 1]) for _ in range(side)] for _ in range(side)]


def make(n, R):
    side = math.isqrt(n)
    side = R.choice([1, 2, 4]) if n < 20 else side
    return [grid01(R, side)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
