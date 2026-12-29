import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    letters, longest = ('ab', 4) if n < 20 else ('abc', 9)
    return [sorted({word(R, R.randint(1, longest), letters) for _ in range(n if n < 20 else 3 * n)})[:n]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
