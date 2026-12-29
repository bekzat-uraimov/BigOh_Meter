import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    return [[R.randint(1, 9)] + ints(R, n - 1, 0, 9), [R.randint(1, 9)] + ints(R, R.randint(0, n - 1), 0, 9)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
