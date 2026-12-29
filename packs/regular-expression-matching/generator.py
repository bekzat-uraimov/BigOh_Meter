import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 8:
        return [word(R, n, 'ab'), ''.join(R.choice(['a', 'b', '.', 'a*', 'b*', '.*']) for _ in range(R.randint(1, 6)))]
    return ['a' * (n - 1) + 'b', 'a*' * 8 + 'c']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 7), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
