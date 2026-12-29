import random


def make(n, R):
    j = R.randint(1, n) if n < 20 else n
    t = [[i, j] for i in range(1, n + 1) if i != j]
    if n < 20 and n > 1:
        t += [p for p in ([a, b] for a in range(1, n + 1) for b in range(1, n + 1) if a != b) if p not in t and R.random() < .1]
    R.shuffle(t)
    return [n, t]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
