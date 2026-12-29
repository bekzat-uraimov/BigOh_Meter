import random


def make(n, R):
    return [[R.randint(0, 3) for _ in range(n)] if n < 20 else [n - i for i in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
