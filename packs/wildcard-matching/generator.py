import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 9:
        return [word(R, n, 'ab'), word(R, R.randint(1, 6), 'ab?**')]
    return ['a' * n, '*a' * 6 + '*b'] if n < 20 else ['a' * n, '*' + 'a' * (n // 2) + 'b']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
