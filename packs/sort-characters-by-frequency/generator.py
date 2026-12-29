import random
import string
from collections import Counter


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [word(R, n, 'aabcA' if n < 20 else string.ascii_letters + string.digits)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def by_frequency(args, got, want):
    count = Counter(args[0])
    blocks = [c for i, c in enumerate(got) if i == 0 or got[i - 1] != c]
    sizes = [count[c] for c in blocks]
    return Counter(got) == count and len(blocks) == len(count) and sizes == sorted(sizes, reverse=True)
