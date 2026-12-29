import random


def make(n, R):
    return [R.sample(range(-10, 11), min(n, 6))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 5), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
