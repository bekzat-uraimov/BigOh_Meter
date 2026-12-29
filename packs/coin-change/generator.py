import random


def make(n, R):
    return [R.sample(range(1, 8), R.randint(1, 3)), R.randint(0, 12)] if n < 10 else [[1, 2, 5] if n < 100 else [1, 2, 5, 10, 25, 50, 100, 186, 419, 83, 408, 7], n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
