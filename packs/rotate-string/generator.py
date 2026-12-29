import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    s = word(R, n, 'ab')
    k = R.randrange(n)
    return [s, s[k:] + s[:k] if R.random() < .6 else word(R, n, 'ab')] if n < 20 else ['a' * n, 'a' * (n - 1) + 'b']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
