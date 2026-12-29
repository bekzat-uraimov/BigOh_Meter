import random


def make(n, R):
    n = max(n, 3)
    c = R.randint(1, n)
    return [[R.sample([c, i], 2) for i in range(1, n + 1) if i != c]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
