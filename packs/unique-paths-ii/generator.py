import random


def make(n, R):
    if n < 6:
        return [[[int(R.random() < .2) for _ in range(4)] for _ in range(n)]]
    return [[[0] * n for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 5), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
