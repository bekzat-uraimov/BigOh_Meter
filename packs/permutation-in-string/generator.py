import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [word(R, R.randint(1, 4), 'abc'), word(R, n, 'abc')] if n < 20 else [word(R, n // 2 - 1, 'ab') + 'z', word(R, n, 'ab')]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
