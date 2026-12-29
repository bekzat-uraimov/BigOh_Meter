import random


def make(n, R):
    if n > 20:
        return ['1' + '+3*2-6/3' * ((n - 1) // 8)]
    return [' '.join(str(R.randint(0, 20)) + R.choice(['+', '-', '*']) for _ in range(n)) + str(R.randint(1, 9)) + '/' + str(R.randint(1, 5))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
