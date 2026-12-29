import random


def make(n, R):
    return [[[R.randint(-10**4, 10**4), R.choice([None, R.randrange(n)])] for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[]], [[]]] + [small(seed) for seed in range(40)]
