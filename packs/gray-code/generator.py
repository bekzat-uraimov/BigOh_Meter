import random


def make(n, R):
    return [n]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def gray_code(args, got, want):
    size = 2 ** args[0]
    return (got[0] == 0 and sorted(got) == list(range(size))
            and all((got[i - 1] ^ got[i]).bit_count() == 1 for i in range(size)))
