import random


def make(n, R):
    if n > 20:
        return [list(range(1, n)) + [n - 1]]
    a = list(range(1, n + 1))
    a.append(R.choice(a))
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
