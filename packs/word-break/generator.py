import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 10:
        return [word(R, n, 'ab'), sorted({word(R, R.randint(1, 3), 'ab') for _ in range(3)})]
    return ['a' * (n - 1) + 'b', ['a', 'aa', 'aaa', 'aaaa']]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
