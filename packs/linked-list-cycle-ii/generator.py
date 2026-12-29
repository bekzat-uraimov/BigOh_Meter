import random


def make(n, R):
    return [R.sample(range(-100000, 100001), n), R.randint(-1, n - 1) if n < 20 else n // 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [[args]]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return [args]


def edge_cases():
    return [[[[], -1]]] + [small(seed) for seed in range(40)]
