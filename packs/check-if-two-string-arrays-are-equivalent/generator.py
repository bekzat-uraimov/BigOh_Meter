import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    s = word(R, n, 'ab')
    k = R.randint(1, n)
    t = s if n > 20 or R.random() < .7 else word(R, n, 'ab')
    return [list(s), [x for x in (t[:k], t[k:]) if x]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
