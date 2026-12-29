import math
import random


def make(n, R):
    return [R.sample(range(50), n) if n < 20 else list(range(n))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def is_peak(args, got, want):
    a = [-math.inf, *args[0], -math.inf]
    return 0 <= got < len(args[0]) and a[got] < a[got + 1] > a[got + 2]
