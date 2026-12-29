import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [word(R, n, 'abc'), word(R, R.randint(0, 6), 'abc')] if n < 5 else [word(R, n, 'abc'), word(R, n, 'xyz')]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 4), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
