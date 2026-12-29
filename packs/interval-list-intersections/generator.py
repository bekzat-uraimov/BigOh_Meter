import random


def make(n, R):
    def side():
        p = sorted(R.sample(range(4 * n), 2 * n))
        return [[p[i], p[i + 1]] for i in range(0, 2 * n, 2)]
    return [side(), side() if R.random() < .9 else []]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
