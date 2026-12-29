import random


def make(n, R):
    tail = R.randint(0, 3) if n < 20 else n // 100
    values = R.sample(range(1, 100001), 2 * n + tail)
    return [[values[:n], values[n:2 * n if n > 20 else n + R.randint(1, n)], values[2 * n:]]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
