import math
import random


def make_side(n, R):
    a = [[int(i == j) for j in range(n)] for i in range(n)]
    for i in range(1, n):
        if n > 6 or R.random() < .6:
            j = i - 1 if n > 6 else R.randrange(i)
            a[i][j] = a[j][i] = 1
    return [a]


def make(n, R):
    return make_side(math.isqrt(n), R)


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make_side(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
