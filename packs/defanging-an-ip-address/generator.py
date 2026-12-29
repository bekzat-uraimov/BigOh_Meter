import random


def make(n, R):
    return ['.'.join(str(R.randint(100 if n > 14 else 0, 255)) for _ in range(4))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
