import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [word(R, R.randint(1, 4), 'abc'), word(R, n, 'abc')]
    return ['b' * (n // 2), 'a' * (n // 2) + 'b' * (n // 2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
