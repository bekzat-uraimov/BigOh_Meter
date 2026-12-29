import random


def make(n, R):
    b = R.sample(range(10**4), n) if n < 20 else list(range(n, 0, -1))
    return [R.sample(b, R.randint(1, n) if n < 20 else n), b]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
