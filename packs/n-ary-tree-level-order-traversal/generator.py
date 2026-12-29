import random


def nary(R, n, lo, hi):
    kids = [[] for _ in range(n)]
    for i in range(1, n):
        kids[R.randrange(max(0, i - 50), i)].append(i)
    order = [0]
    for i in order:
        order += kids[i]
    out = [R.randint(lo, hi), None]
    for i in order:
        out += [R.randint(lo, hi) for _ in kids[i]] + [None]
    while out[-1] is None:
        out.pop()
    return out


def make(n, R):
    return [nary(R, n, 0, 10**4)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[]]] + [small(seed) for seed in range(40)]
