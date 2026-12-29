import random


def make(n, R):
    n = max(n, 3)
    e = [[R.randint(1, i - 1) if n < 20 else i - 1, i] for i in range(2, n + 1)]
    have = {tuple(x) for x in e}
    extra = [[a, b] for a, b in ([1, n], [1, 2], [2, 3], [1, 3]) if (a, b) not in have][:1]
    e += extra
    if n < 20:
        R.shuffle(e)
    return [e]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
