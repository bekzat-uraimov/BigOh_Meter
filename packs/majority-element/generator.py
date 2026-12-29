import random


def make(n, R):
    m = n // 2 + 1
    return [list(range(1, n - m + 1)) + [-7] * m]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
