import random


def make(n, R):
    a = list(range(1, n // 2 if n > 20 else n + 1)) * 2 + [-7, 10**6]
    R.shuffle(a)
    return [a]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
