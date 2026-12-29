import random


def make(n, R):
    if n < 20:
        e = [[a, b] for a in range(n + 1) for b in range(a) if R.random() < .5] or [[0, 1]]
        return [n + 1, e, [R.choice([.25, .5, 1.0]) for _ in e], 0, n]
    return [n, [[i, i - 1] for i in range(n - 1, 0, -1)], [1.0] * (n - 1), 0, n - 1]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
