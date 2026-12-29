import random


def make(n, R):
    cap = R.randint(1, 3) if n < 20 else min(3000, n // 4)
    ops, args = ["LRUCache"], [[cap]]
    for _ in range(n):
        if R.random() < .5:
            ops.append("put"); args.append([R.randint(0, 2 * cap), R.randint(0, 10**5)])
        else:
            ops.append("get"); args.append([R.randint(0, 2 * cap)])
    return [ops, args]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
