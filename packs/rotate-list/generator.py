import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    return [ints(R, n, -100, 100), R.randint(0, 2 * n) if n < 20 else 1999999999]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[], 2]] + [small(seed) for seed in range(40)]
