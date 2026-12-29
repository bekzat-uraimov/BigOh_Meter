import random


def make(n, R):
    if n < 10:
        return [[[R.choice([0, 1, 1, 2]) for _ in range(R.choice([3]))] for _ in range(n)]]
    return [[[2] + [1] * 9] + [[1] * 10 for _ in range(9)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
