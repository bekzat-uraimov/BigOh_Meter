import random
from collections import Counter


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [word(R, n, 'abc'), word(R, R.randint(1, 3), 'abc')]
    return ['a' * (n // 2) + 'b' + 'a' * (n // 2 - 1), 'b' + 'a' * (n // 4)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def valid_window(args, got, want):
    s, t = args
    return len(got) == len(want) and got in s and (not want or not Counter(t) - Counter(got))
