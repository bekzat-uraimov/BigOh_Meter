import random


def make(n, R):
    a = sorted(R.sample(range(-10**4, 10**4) if n > 20 else range(12), min(n, 12) if n < 20 else n))
    k = R.randrange(len(a))
    return [a[k:] + a[:k], R.randint(0, 12) if n < 20 else 10**4]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
