import random


def make(n, R):
    if n > 20:
        return [['5'] * (n // 2 + 1) + ['C'] * (n // 2 - 1)]
    out, d = [], 0
    for _ in range(n):
        op = R.choice([str(R.randint(-9, 9)), 'C', '+', 'D']) if d > 1 else '3'
        d += -1 if op == 'C' else 1
        out.append(op)
    return [out]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
