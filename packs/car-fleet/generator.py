import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    t = 30 if n < 20 else 10**6
    return [t, R.sample(range(t), n), ints(R, n, 1, 5)] if n < 20 else [t, list(range(n)), list(range(1, n + 1))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
