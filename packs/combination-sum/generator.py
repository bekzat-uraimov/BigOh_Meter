import random


def make(n, R):
    return [R.sample(range(2, 9), R.randint(1, 4)), R.randint(1, 10)] if n < 20 else [[2, 3, 7, 11, 13], n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
