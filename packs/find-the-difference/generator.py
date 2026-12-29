import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    s = word(R, n, 'abcdef')
    if n > 20:
        return [s, s + 'z']
    t = list(s + R.choice('abcxyz'))
    R.shuffle(t)
    return [s, ''.join(t)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
