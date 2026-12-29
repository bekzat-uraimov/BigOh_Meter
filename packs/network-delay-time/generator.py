import random


def make(n, R):
    if n > 20:
        e = [[i, i - 1, 1] for i in range(2, n + 1)] + [[a, b, 100] for a in range(1, n + 1) for b in range(1, n + 1) if a - b > 1 or b > a]
        return [e[:6000], n, n]
    e = [[a, b, R.randint(0, 9)] for a in range(1, n + 1) for b in range(1, n + 1) if a != b and R.random() < .5]
    return [e or [[1, 2, 1]], max(n, 2), 1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
