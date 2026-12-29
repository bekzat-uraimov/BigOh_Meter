import random


def make(n, R):
    if n < 20:
        return [sorted(R.sample(range(1, 60), n)), [R.randint(1, 5), R.randint(4, 15), R.randint(10, 40)]]
    return [list(range(1, n + 1)), [2, 7, 15]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
