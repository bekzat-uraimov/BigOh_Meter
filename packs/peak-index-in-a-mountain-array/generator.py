import random


def make(n, R):
    k = R.randint(1, n) if n < 20 else n - 2
    up = list(range(k)) + [n + 5]
    return [up + list(range(n + 2 - len(up), 0, -1) if n < 20 else [0])]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
