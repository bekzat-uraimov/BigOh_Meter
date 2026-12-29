import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [''.join(R.sample('abcde', 4)), word(R, n, 'abcdef')]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def in_order(args, got, want):
    order, s = args
    place = [order.index(c) for c in got if c in order]
    return place == sorted(place) and sorted(got) == sorted(s)
