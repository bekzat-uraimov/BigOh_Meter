import random


def make(n, R):
    ops, args = ["RandomizedSet", "insert"], [[], [0]]
    for i in range(1, n):
        ops.append("insert" if i < n // 2 else R.choice(["insert", "remove", "getRandom"]))
        args.append([] if ops[-1] == "getRandom" else [i if i < n // 2 else R.randint(1, 2 * n)])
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


def valid_random(args, got, want):
    held = set()
    for op, call, a, b in zip(*args, got, want):
        if op == 'getRandom':
            if a not in held:
                return False
        elif a != b:
            return False
        elif op == 'insert':
            held.add(call[0])
        elif op == 'remove':
            held.discard(call[0])
    return len(got) == len(want)
