import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n < 20:
        return [ints(R, n, 0, 6), ints(R, n, 0, 6)]
    return [[1] * (n - 1) + [0], [1] * (n - 1) + [1]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def valid_start(args, got, want):
    gas, cost = args
    if got == want:
        return True
    if want == -1 or not 0 <= got < len(gas):
        return False
    tank = 0
    for i in range(got, got + len(gas)):
        tank += gas[i % len(gas)] - cost[i % len(gas)]
        if tank < 0:
            return False
    return True
