import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    return [ints(R, n + 2, -20, 20), R.randint(-40, 40)] if n < 20 else [[2 * x for x in ints(R, n, -500, 500)], 1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def as_close(args, got, want):
    return abs(got - args[1]) == abs(want - args[1])
