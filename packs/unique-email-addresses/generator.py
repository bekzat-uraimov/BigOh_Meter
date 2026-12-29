import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    letters, size = ('ab.+', 3) if n < 20 else ('ab.', 20)
    return [['a' + word(R, size, letters) + '@' + R.choice(['x', 'y']) + '.com' for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
