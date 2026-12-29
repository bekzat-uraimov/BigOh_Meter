import math
import random


def make(n, R):
    side = math.isqrt(n)
    side, jumps = (max(n, 2), .4) if n < 20 else (side, 0)
    b = [[R.randint(1, side * side) if R.random() < jumps else -1 for _ in range(side)] for _ in range(side)]
    b[side - 1][0] = -1
    b[0][0 if side % 2 == 0 else side - 1] = -1
    return [b]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
