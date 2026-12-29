import random


def make(n, R):
    return [[' '.join('a' * R.randint(1, 3) for _ in range(R.randint(1, 5 if n < 20 else 25))) for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
