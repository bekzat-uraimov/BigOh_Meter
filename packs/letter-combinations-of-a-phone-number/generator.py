import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [word(R, n, '23456789') if n < 2 else '7979'[:n]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = [word(R, R.randint(0, 3), '23456789')]
    return args


def edge_cases():
    return [['']] + [small(seed) for seed in range(40)]
