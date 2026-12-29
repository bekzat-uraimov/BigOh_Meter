import random


def roman(x):
    out = ''
    for v, s in zip((1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1),
                    ('M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I')):
        out += s * (x // v)
        x %= v
    return out


def make(n, R):
    x = R.randint(1, 3999) if n < 20 else 3888
    return [roman(x)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
