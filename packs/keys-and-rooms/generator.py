import random


def make(n, R):
    if n < 20:
        return [[R.sample(range(n + 1), R.randint(0, 2)) for _ in range(n + 1)]]
    return [[[i + 1] for i in range(n - 1)] + [[]]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
