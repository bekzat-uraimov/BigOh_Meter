import random


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def level(kids, vals):
    out, queue = [], [0]
    for i in queue:
        out.append(None if i is None else vals[i])
        if i is not None:
            queue += kids[i]
    while out and out[-1] is None:
        out.pop()
    return out


def shape(R, n):
    kids, free = [[None, None] for _ in range(n)], [(0, 0), (0, 1)]
    for i in range(1, n):
        k = R.randrange(len(free))
        free[k], free[-1] = free[-1], free[k]
        p, side = free.pop()
        kids[p][side] = i
        free += [(i, 0), (i, 1)]
    return kids


def rtree(R, n, lo, hi):
    return level(shape(R, n), ints(R, n, lo, hi))


def make(n, R):
    if n < 20:
        return [rtree(R, n, 0, 1), rtree(R, R.randint(1, 3), 0, 1)]
    return [[1] + [1, None] * (n - 1), [1] + [1, None] * (n // 2 - 2) + [2]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
