import random


def make(n, R):
    a = []
    for _ in range(n):
        x = R.randint(-9, 9)
        a.append(x if R.random() < .4 else [x, [R.randint(-9, 9)]] if R.random() < .6 else [[]])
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
