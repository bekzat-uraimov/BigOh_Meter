import math
import random


def make_side(n, R):
    g = [[int(R.random() < (.35 if n < 6 else .1)) for _ in range(n)] for _ in range(n)]
    g[0][0] = g[-1][-1] = 0
    return [g]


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
