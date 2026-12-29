import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    a = ints(R, n, 0, 9 if n < 20 else 1000)
    d = sorted(set(a))
    return [a, R.sample(d, R.randint(1, len(d)) if n < 20 else len(d) // 2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
