import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    a = sorted(ints(R, n, 0, 6)) if n < 20 else sorted(ints(R, n, -10**4, 9999))
    k = R.randrange(n)
    return [a[k:] + a[:k], R.randint(0, 6) if n < 20 else 10**4]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
