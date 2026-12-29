import random


def make(n, R):
    m = R.randint(1, 60) if n < 20 else n
    return [m, R.randint(1, min(m, 8)) if n < 20 else m]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
