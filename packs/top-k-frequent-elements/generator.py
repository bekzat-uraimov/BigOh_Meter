import math
import random
from collections import Counter


def make(n, R):
    d = R.randint(1, 5) if n < 20 else (math.isqrt(8 * n + 1) - 1) // 2
    a = [v for i in range(1, d + 1) for v in [i] * i]
    R.shuffle(a)
    return [a, R.randint(1, d)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def top_counts(args, got, want):
    count = Counter(args[0])
    return len(set(got)) == len(want) and sorted(count[x] for x in got) == sorted(count[x] for x in want)
