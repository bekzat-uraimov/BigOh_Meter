import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    return [ints(R, n, -10**5, 10**5), R.randint(-1, n - 1) if n < 20 else -1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [[args]]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return [args]


def edge_cases():
    return [[[[], -1]]] + [small(seed) for seed in range(40)]
