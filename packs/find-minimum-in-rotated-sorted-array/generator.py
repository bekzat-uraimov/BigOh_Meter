import random


def make(n, R):
    a = sorted(R.sample(range(-5000, 5001), n))
    k = R.randrange(n)
    return [a[k:] + a[:k]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
