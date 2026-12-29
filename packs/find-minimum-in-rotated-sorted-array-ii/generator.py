import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    a = sorted(ints(R, n, 0, 5) if n < 20 else ints(R, n, -5000, 5000))
    k = R.randrange(n)
    return [a[k:] + a[:k]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
