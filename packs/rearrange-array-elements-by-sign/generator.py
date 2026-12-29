import random


def make(n, R):
    a = [R.randint(1, 10**5) for _ in range(n // 2 or 1)]
    a = a + [-x for x in a]
    if n < 20:
        R.shuffle(a)
    return [a]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
