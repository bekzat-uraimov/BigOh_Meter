import random


def make(n, R):
    w = 10 if n < 20 else 10**6
    return [[list(p) for p in dict.fromkeys((R.randint(-w, w), R.randint(-w, w)) for _ in range(n))]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
