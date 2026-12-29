import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    w = 5 if n < 9 else 2 ** 28
    return [ints(R, n, -w, w) for _ in range(4)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 4), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
