import random


def make(n, R):
    return [[[R.randint(1, 5 if n < 20 else 1000), R.randint(1, 9 if n < 20 else 1000)] for _ in range(n)], R.randint(1, 20) if n < 20 else 10**6]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
