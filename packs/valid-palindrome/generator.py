import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [word(R, n, 'aA, ')]
    h = word(R, n // 2, 'abcXYZ')
    return [h + ', ' + h[::-1]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [['No lemon?'], ['...!'], ['7, x 7']] + [small(seed) for seed in range(40)]
