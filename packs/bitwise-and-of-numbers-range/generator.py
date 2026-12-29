import random


def make(n, R):
    if n < 20:
        a = R.randint(0, 60)
        return [a, a + R.randint(0, 9)]
    return [2**30, min(2**31 - 1, 2**30 + n)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
