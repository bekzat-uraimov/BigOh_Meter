import random


def make(n, R):
    if n > 20:
        return ['.'.join(['1'] * (n // 2)), '.'.join(['1'] * (n // 2))]
    return ['.'.join(R.choice(['0', '1', '01']) for _ in range(R.randint(1, 3))) for _ in range(2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
