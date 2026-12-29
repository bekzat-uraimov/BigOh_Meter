import random


def make(n, R):
    return [R.randint(2, 4), R.randint(1, 30)] if n not in (5, 9) else [n, 25 if n == 5 else 45]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
