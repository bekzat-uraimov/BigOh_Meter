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


def bst(R, n):
    kids, order, stack, i = shape(R, n), {}, [], 0
    while stack or i is not None:
        while i is not None:
            stack.append(i)
            i = kids[i][0]
        i = stack.pop()
        order[i] = 3 * len(order)
        i = kids[i][1]
    return level(kids, order)


def make(n, R):
    t = [None if x is None else x + 1 for x in bst(R, n)]
    a = 3 * R.randrange(n) + 1
    return [t, a, min(3 * n - 2, a + 3 * R.randint(0, 3))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
