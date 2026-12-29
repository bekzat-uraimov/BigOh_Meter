import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    k = n if n < 20 else n // 8
    a = [word(R, 2 if n < 20 else 4, 'abA') for _ in range(k)] + ['Win'] * (k + 1 if n < 20 else k // 4 + 5)
    R.shuffle(a)
    return [''.join(w + R.choice([' ', ', ', '. ']) for w in a) + 'win', ['ab', 'zz']]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
