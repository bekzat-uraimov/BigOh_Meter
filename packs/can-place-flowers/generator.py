import random


def make(n, R):
    a = [0] * n
    if n < 20:
        for i in range(n):
            a[i] = int(R.random() < .3 and (i == 0 or a[i - 1] == 0))
    return [a, R.randint(0, n) if n < 20 else n // 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
