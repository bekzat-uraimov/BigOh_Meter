import random


def make(n, R):
    return [[R.choice([5, 5, 10, 20]) for _ in range(n)]] if n < 20 else [[5] * (n // 2) + [10] * (n // 2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
