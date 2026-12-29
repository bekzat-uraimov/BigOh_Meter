import random


def make(n, R):
    ops, args, size = ["MyStack"], [[]], 0
    for i in range(n):
        op = "push" if size == 0 or i < n // 3 else R.choice(["push", "pop", "top", "top", "empty"])
        size += (op == "push") - (op == "pop")
        ops.append(op); args.append([R.randint(1, 9)] if op == "push" else [])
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
