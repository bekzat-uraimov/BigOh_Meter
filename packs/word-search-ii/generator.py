import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [[[R.choice('ab') for _ in range(3)] for _ in range(3)], sorted({word(R, R.randint(1, 5), 'ab') for _ in range(n)})]
    return [[[R.choice('abcd') for _ in range(8)] for _ in range(8)], sorted({word(R, 10, 'abcd') for _ in range(n)})]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
