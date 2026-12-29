import random


def make(n, R):
    ops, args = ["MedianFinder"], [[]]
    for _ in range(n):
        ops += ["addNum", "findMedian"]
        args += [[R.randint(-10**5, 10**5)], []]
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
