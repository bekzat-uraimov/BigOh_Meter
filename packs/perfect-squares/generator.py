import random


def make(n, R):
    return [R.randint(1, 200) if n < 20 else n - n % 8 + 3 - 8 * (n > 9990)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
