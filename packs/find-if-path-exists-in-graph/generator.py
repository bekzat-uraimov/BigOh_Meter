import random


def make(n, R):
    if n < 20:
        return [n, [[a, b] for a in range(n) for b in range(a) if R.random() < .3], R.randrange(n), R.randrange(n)]
    return [n, [[i, i - 1] for i in range(n - 1, 0, -1)], 0, n - 1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
