import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    w = word(R, R.randint(1, 3), 'AB')
    if n > 20:
        return ['A' * n, 'A' * (n - 1)]
    return [w * R.randint(1, 4), (w if R.random() < .8 else 'AB') * R.randint(1, 4)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
