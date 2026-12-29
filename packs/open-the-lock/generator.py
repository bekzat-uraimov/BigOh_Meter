import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    t = word(R, 4, '019') if n < 20 else '5555'
    return [sorted({w for w in (word(R, 4, '019' if n < 20 else '123456789') for _ in range(n)) if w != t} | {'9999' if t != '9999' else '1111'})[:500], t]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
