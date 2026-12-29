import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 12:
        return [word(R, n, 'ab'), word(R, R.randint(1, 4), 'ab')]
    return ['a' * n, 'a' * (n // 2)] if n < 20 else ['a' * (n // 2) + 'b' * (n // 2), 'b' + 'a' * (n // 2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
