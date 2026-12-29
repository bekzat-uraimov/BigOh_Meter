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


def walk(tree, order):
    it = iter(tree)
    root = [next(it), None, None]
    queue = [root]
    for node in queue:
        for side in (1, 2):
            v = next(it, None)
            if v is not None:
                node[side] = [v, None, None]
                queue.append(node[side])
    def go(t):
        if t is None:
            return []
        a, b = go(t[1]), go(t[2])
        return [t[0]] + a + b if order == 'pre' else a + [t[0]] + b if order == 'in' else a + b + [t[0]]
    return go(root)


def make(n, R):
    return [bst(R, n), R.randint(0, 3 * n)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def bst_without(args, got, want):
    seen = walk(got, 'in') if got else []
    return seen == sorted(x for x in args[0] if x is not None and x != args[1])
