import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [''.join(sorted(word(R, n, 'abcd'))) if R.random() < .5 else word(R, n, 'abcd')]
    return ['a' + word(R, n - 2, 'bcdefghijklmnopqrstuvwxyz') + 'a']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
