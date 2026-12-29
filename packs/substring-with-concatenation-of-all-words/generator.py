import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [word(R, n * 2, 'ab'), [word(R, 2, 'ab') for _ in range(R.randint(1, 3))]]
    return ['a' * n, ['aa'] * (n // 6)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
