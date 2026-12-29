import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n > 20:
        return [list(range(n))]
    a = sorted(set(ints(R, n, 0, 9)))
    return [a + R.choice([sorted(set(ints(R, 3, 0, 9)))[::-1], []])]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
