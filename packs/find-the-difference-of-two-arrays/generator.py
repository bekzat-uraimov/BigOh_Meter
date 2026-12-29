import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n < 20:
        return [ints(R, n, -6, 6), ints(R, n, -6, 6)]
    return [list(range(n)), list(range(-n, 0))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def same_groups(args, got, want):
    return [sorted(x) for x in got] == [sorted(x) for x in want]
