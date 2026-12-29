import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    s = word(R, n, 'ab') if n < 20 else 'a' * (n // 2) + 'b' * (n // 2)
    return [s, word(R, n, 'ab') if n < 20 else s[::-1]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [['abc', 'ab']] + [small(seed) for seed in range(40)]
