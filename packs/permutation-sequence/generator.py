import math
import random


def make(n, R):
    m = min(n, 6) if n < 9 else n
    return [m, R.randint(1, math.factorial(m)) if n < 9 else math.factorial(9)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
