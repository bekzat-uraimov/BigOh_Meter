import random


def make(n, R):
    ops, args = ["MyHashSet"], [[]]
    for _ in range(n):
        ops.append(R.choice(["add", "add", "remove", "contains"]))
        args.append([R.randint(0, 5 if n < 20 else 10**6)])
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
