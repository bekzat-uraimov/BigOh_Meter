import random


def make(n, R):
    q = []
    for i in range(n):
        x = R.randint(0, 30) if n < 20 else R.randint(0, 10**8) * 10
        q.append([x, x + R.randint(1, 8)])
    return [["MyCalendar"] + ["book"] * n, [[]] + q]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
