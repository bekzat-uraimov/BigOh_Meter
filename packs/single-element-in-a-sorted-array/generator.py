import random


def make(n, R):
    m = n if n < 20 else n // 2
    k = R.randint(0, m)
    return [[v for i in range(m + 1) for v in ([i] if i == k else [i, i])]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
