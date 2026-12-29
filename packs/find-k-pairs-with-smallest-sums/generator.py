import random
from collections import Counter


def ints(R, n, lo, hi):
    return [R.randint(lo, hi) for _ in range(n)]


def make(n, R):
    if n < 20:
        a, b = sorted(ints(R, n, 0, 9)), sorted(ints(R, R.randint(1, 5), 0, 9))
        return [a, b, R.randint(1, len(a) * len(b))]
    return [sorted(ints(R, n, -10**9, 10**9)), sorted(ints(R, n, -10**9, 10**9)), min(n, 10**4)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def same_sums(args, got, want):
    a, b, k = args
    left, right = Counter(a), Counter(b)
    used = Counter(map(tuple, got))
    return (sorted(map(sum, got)) == sorted(map(sum, want))
            and all(n <= left[x] * right[y] for (x, y), n in used.items()))
