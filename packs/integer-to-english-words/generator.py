import random


def make(n, R):
    return [R.randint(0, 10 ** R.randint(1, 9)) if n < 20 else n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
