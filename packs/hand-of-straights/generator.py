import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n < 20:
        return [ints(R, 2 * n, 1, 4), R.choice([1, 2, 2])]
    a = list(range(n))
    R.shuffle(a)
    return [a, 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[4, 5, 6, 9], 3]] + [small(seed) for seed in range(40)]
