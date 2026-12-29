import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    p = word(R, n, 'abc')
    w = {'a': 'dog', 'b': 'cat', 'c': 'emu'}
    return [p, ' '.join(w[c] if n > 20 or R.random() < .9 else 'dog' for c in p)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
