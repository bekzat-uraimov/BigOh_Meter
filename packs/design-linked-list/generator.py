import random


def make(n, R):
    ops, args = ["MyLinkedList"], [[]]
    for i in range(n):
        op = R.choice(["addAtHead", "addAtTail", "addAtTail", "addAtIndex", "get", "deleteAtIndex"]) if n < 20 or i > n // 2 else "addAtTail"
        k = R.randint(0, 4 if n < 20 else n // 2)
        ops.append(op)
        args.append([R.randint(0, 99)] if op in ("addAtHead", "addAtTail") else [k, R.randint(0, 99)] if op == "addAtIndex" else [k])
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
