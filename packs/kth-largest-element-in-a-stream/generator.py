import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    k = R.randint(1, n)
    return [["KthLargest"] + ["add"] * n, [[k, ints(R, n, -10**4, 10**4)]] + [[x] for x in ints(R, n, -10**4, 10**4)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
