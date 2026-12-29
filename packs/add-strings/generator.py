import random


def make(n, R):
    return [str(R.randint(0, 10 ** n - 1)), str(R.randint(0, 999))] if n < 20 else ['9' * n, '9' * n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
