import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    q = [sorted([R.randrange(n), R.randrange(n)]) for _ in range(n)]
    return [["NumArray"] + ["sumRange"] * n, [[ints(R, n, -10**5, 10**5)]] + q]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
