import math
import random


def make(n, R):
    side, wide = (n, R.randint(1, 4)) if n < 20 else (math.isqrt(n), math.isqrt(n))
    g = [[(i - j) % 5 for j in range(wide)] for i in range(side)]
    if n < 20 and R.random() < .4:
        g[R.randrange(side)][R.randrange(wide)] = 9
    return [g]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
