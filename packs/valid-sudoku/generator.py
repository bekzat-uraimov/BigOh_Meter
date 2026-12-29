import random


def make(n, R):
    g = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    if n < 20:
        for _ in range(R.randint(30, 60)):
            g[R.randrange(9)][R.randrange(9)] = '.'
        if R.random() < .5:
            g[R.randrange(9)][R.randrange(9)] = str(R.randint(1, 9))
    return [g]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
