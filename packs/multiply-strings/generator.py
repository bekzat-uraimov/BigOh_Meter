import random


def make(n, R):
    a, b = R.randint(0, 10 ** min(n, 5) - 1), R.randint(0, 999)
    return [str(a), str(b)] if n < 20 else ['9' * n, '9' * n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
