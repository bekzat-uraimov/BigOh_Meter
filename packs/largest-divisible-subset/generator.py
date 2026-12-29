import random


def make(n, R):
    if n < 9:
        return [R.sample(range(1, 25), n)]
    return [[2 ** i for i in range(n)] if n < 20 else list(range(1, n + 1))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def divisible_subset(args, got, want):
    a = sorted(got)
    return len(a) == len(want) and set(a) <= set(args[0]) and all(y % x == 0 and x != y for x, y in zip(a, a[1:]))
