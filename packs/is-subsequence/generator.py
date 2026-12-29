import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    t = word(R, n, 'abc')
    return [''.join(c for c in t if R.random() < .5)[:100] if R.random() < .7 else word(R, min(n, 100), 'abc'), t]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
