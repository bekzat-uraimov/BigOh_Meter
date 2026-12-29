import random


def make(n, R):
    a = [[4 * i, 4 * i + R.randint(0, 3)] for i in range(n)]
    x, wide = (R.randint(0, 4 * n), R.randint(0, 2 * n)) if n < 20 else (n, 2 * n)
    return [a, [x, x + wide]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
