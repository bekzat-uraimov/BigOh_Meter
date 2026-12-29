import random


def make(n, R):
    ops, args = ["TimeMap"], [[]]
    for i in range(1, n + 1):
        if i < n // 2 or R.random() < .5:
            ops.append("set"); args.append([R.choice(["a", "b"]), "v" + str(i), i])
        else:
            ops.append("get"); args.append([R.choice(["a", "b", "c"]), R.randint(1, n)])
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
