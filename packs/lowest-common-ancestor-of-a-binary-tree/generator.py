import random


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


def distinct_tree(R, n):
    return level(shape(R, n), R.sample(range(1, n + 1), n))


def make(n, R):
    if n > 20:
        return [[1] + [x for v in range(2, n + 1) for x in (v, None)], n, n - 1]
    t = distinct_tree(R, n + 1)
    p, q = R.sample([x for x in t if x is not None], 2)
    return [t, p, q]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
