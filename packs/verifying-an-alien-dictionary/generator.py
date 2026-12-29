import random
import string


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    o = list(string.ascii_lowercase)
    R.shuffle(o)
    o = ''.join(o)
    a = [word(R, R.randint(1, 3) if n < 20 else 20, o[:3]) for _ in range(n)]
    return [sorted(a, key=lambda w: [o.index(c) for c in w]) if n > 20 or R.random() < .6 else a, o]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
