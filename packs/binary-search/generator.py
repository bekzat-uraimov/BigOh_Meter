import random


def make(n, R):
    return [sorted(R.sample(range(-9999, 9999) if n > 20 else range(20), n)), R.randint(0, 20) if n < 20 else 9999]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
