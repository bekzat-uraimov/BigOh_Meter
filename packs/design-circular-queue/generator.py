import random


def make(n, R):
    size = R.randint(1, 4) if n < 20 else n // 3
    ops, args = ["MyCircularQueue"], [[size]]
    for i in range(n):
        op = R.choice(["enQueue", "enQueue", "deQueue", "Front", "Rear", "isEmpty", "isFull"]) if n < 20 or i > size else "enQueue"
        ops.append(op); args.append([R.randint(0, 1000)] if op == "enQueue" else [])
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
