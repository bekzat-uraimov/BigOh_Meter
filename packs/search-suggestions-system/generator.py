import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [sorted({word(R, R.randint(1, 4), 'ab') for _ in range(n)}), word(R, R.randint(1, 5), 'ab')]
    return [['a' * 15 + str(i).translate(str.maketrans('0123456789', 'abcdefghij')) for i in range(n)], 'a' * 20]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
