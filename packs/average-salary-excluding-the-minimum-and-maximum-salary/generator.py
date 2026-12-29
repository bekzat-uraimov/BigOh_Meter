import random


def make(n, R):
    return [sorted((1000 * x for x in R.sample(range(1, 1001), n + 2 if n < 20 else n)), reverse=n > 20)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[5000, 2000, 9000, 4000]], [[7000, 3000, 1000]]] + [small(seed) for seed in range(40)]
