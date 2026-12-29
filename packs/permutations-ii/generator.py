import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    return [ints(R, n, 0, 3) if n < 5 else R.sample(range(-10, 11), n)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 6), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
