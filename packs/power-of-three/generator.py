import random


def make(n, R):
    return [R.choice([R.randint(-5, 100), 3 ** R.randint(0, 19)]) if n < 20 else 3**19]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
