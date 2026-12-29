import random


def make(n, R):
    m = n + 1 if n < 9 else n
    flights = [[a, b, R.randint(1, 100)] for a in range(m) for b in range(a + 1, m) if n > 8 or R.random() < .7]
    return [m, flights, 0, m - 1, R.randint(0, m - 1) if n < 9 else m - 2]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 7), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
