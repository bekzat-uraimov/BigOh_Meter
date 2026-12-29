import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    return [sorted(ints(R, n, -9, 9) if n < 20 else ints(R, n, -10**4, 10**4)), R.randint(1, n) if n < 20 else n // 2, R.randint(-10, 10)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
