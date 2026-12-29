import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n < 20:
        return [[sorted(ints(R, R.randint(0, 4), -9, 9)) for _ in range(n)]]
    return [[[R.randint(-10**4, 10**4)] for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[]], [[[], []]], [[]]] + [small(seed) for seed in range(40)]
