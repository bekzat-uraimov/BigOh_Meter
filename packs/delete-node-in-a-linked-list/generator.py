import random


def make(n, R):
    return [[R.sample(range(-1000, 1001), n + 1 if n < 20 else n), R.randrange(n) if n < 20 else 0]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
