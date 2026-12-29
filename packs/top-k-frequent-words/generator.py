import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    a = [word(R, 2 if n < 20 else 4, 'ab' if n < 20 else 'abcdefg') for _ in range(n)]
    return [a, R.randint(1, len(set(a))) if n < 20 else 10]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
