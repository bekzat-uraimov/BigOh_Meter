import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n < 20:
        return [[[x, x + R.randint(1, 5)] for x in ints(R, n, 0, 20)]]
    a = [[3 * i, 3 * i + 1] for i in range(n)]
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
