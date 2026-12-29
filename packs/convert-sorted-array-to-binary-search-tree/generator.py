import random


def make(n, R):
    return [sorted(R.sample(range(-10**4, 10**4 + 1), n))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def balanced_bst(args, got, want):
    nodes = iter(got)
    root = [next(nodes), None, None]
    queue = [root]
    for node in queue:
        for side in (1, 2):
            v = next(nodes, None)
            if v is not None:
                node[side] = [v, None, None]
                queue.append(node[side])
    seen = []
    def height(t):
        if t is None:
            return 0
        a = height(t[1])
        seen.append(t[0])
        b = height(t[2])
        return max(a, b) + 1 if a >= 0 and b >= 0 and abs(a - b) < 2 else -1
    return height(root) > 0 and seen == args[0]
