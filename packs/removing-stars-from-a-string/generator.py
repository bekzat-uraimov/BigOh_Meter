import random


def make(n, R):
    if n > 20:
        return ['a' * (n // 2) + '*' * (n // 2)]
    out, d = '', 0
    for _ in range(n):
        star = d and R.random() < .4
        out += '*' if star else R.choice('abc')
        d += -1 if star else 1
    return [out]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
