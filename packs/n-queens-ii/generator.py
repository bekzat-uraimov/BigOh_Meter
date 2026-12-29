import random


def make(n, R):
    return [min(n, 7) if n < 8 else n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 6), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
