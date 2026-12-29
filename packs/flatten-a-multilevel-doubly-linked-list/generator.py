import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n > 20:
        return [ints(R, n // 2, 1, 99) + [None, None, None] + ints(R, n // 2, 1, 99)]
    a, prev = ints(R, n, 1, 9), n
    for _ in range(R.randint(0, 2)):
        size = R.randint(1, 4)
        a += [None] + [None] * R.randrange(prev) + ints(R, size, 1, 9)
        prev = size
    return [a]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[]]] + [small(seed) for seed in range(40)]
