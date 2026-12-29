import random


def make(n, R):
    m = max(n, 2)
    return [[[j for j in range(i + 1, m) if n > 6 or R.random() < .5] for i in range(m)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
