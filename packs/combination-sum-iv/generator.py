import random


def make(n, R):
    if n < 15:
        return [R.sample(range(1, 9), R.randint(1, 3)), R.randint(1, 12)]
    return [[1, 2, 5] if n < 100 else list(range(n // 4, n // 4 + 50)), n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
