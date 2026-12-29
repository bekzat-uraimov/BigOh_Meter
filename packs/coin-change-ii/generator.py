import random


def make(n, R):
    return [R.randint(0, 15), R.sample(range(1, 9), R.randint(1, 4))] if n < 20 else [n, [1, 2, 5, 10, 25]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
