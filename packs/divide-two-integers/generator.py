import random


def make(n, R):
    return [R.randint(-200, 200), R.choice([-7, -3, -1, 1, 2, 5])] if n < 20 else [n, 1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
