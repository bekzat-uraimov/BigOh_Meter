import random


def make(n, R):
    return [sorted(R.sample(range(1, 3 * n if n < 20 else n + 1), n)), R.randint(1, 15) if n < 20 else n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
