import random


def make(n, R):
    return [sorted(R.sample(range(-n, n), n)), R.randint(-n, n) if n < 20 else n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
