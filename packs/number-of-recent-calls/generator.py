import random


def make(n, R):
    return [["RecentCounter"] + ["ping"] * n, [[]] + [[x] for x in sorted(R.sample(range(1, 9000 if n < 20 else 10**6), n))]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
