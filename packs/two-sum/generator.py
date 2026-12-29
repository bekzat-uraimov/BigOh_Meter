import random


def make(n, R):
    a = [2 ** i for i in range(n + 1)] if n < 20 else list(range(1, n + 1))
    if n < 20:
        R.shuffle(a)
    return [a, a[-1] + a[-2]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
