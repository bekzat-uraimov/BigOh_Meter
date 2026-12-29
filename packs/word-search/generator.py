import math
import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    side = math.isqrt(n)
    if n < 20:
        return [[[R.choice('AB') for _ in range(3)] for _ in range(3)], word(R, R.randint(1, 6), 'AB')]
    b = [['A'] * side for _ in range(side)]
    b[0][0] = 'B'
    return [b, 'A' * 9 + 'BB']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
