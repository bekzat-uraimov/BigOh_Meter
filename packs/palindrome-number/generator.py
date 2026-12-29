import random


def make(n, R):
    return [R.choice([R.randint(-5, 300), 1221, 1001, 12321]) if n < 20 else 2147447412]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[-454], [-3]] + [small(seed) for seed in range(40)]
