import random


def make(n, R):
    return [R.randint(1, 4), R.randint(1, 5), R.randint(1, 12)] if n < 4 else [n, 6, 7 * n // 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 3), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
