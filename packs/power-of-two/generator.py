import random


def make(n, R):
    return [R.choice([R.randint(-5, 70), 2 ** R.randint(0, 30)]) if n < 20 else 2**31 - 1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
