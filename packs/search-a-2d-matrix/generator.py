import math
import random


def make(n, R):
    side = math.isqrt(n)
    wide, step = (R.randint(1, 5), 2) if n < 20 else (side, 1)
    side = n if n < 20 else side
    matrix = [[step * (i * wide + j) for j in range(wide)] for i in range(side)]
    return [matrix, R.randint(-1, 2 * side * wide) if n < 20 else side * wide]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
