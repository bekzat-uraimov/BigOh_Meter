import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [word(R, n, 'aab' if n < 20 else 'abcd')]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def reorganized(args, got, want):
    if not want:
        return not got
    return sorted(got) == sorted(args[0]) and all(a != b for a, b in zip(got, got[1:]))
