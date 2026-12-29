import random


def make(n, R):
    return [R.choice([-2.0, 0.5, 1.5, 3.0]), R.randint(-8, 8)] if n < 20 else [1.000000001, n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
