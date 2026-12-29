import itertools
import random


def make(n, R):
    if n < 20:
        pool = [a + b for a in 'abc' for b in 'abc']
        pick = R.sample(pool, min(n + 1, 9))
        return [pick[0], R.choice(pool[:1] + pick[1:]) if pick[0] != 'aa' else pick[-1], pick[1:]]
    left, right = ([''.join(p) for p in itertools.product(abc, repeat=4)] for abc in ('abcdefghij', 'klmnopqrst'))
    return [left[0], right[0], left[1:n // 2 + 1] + right[:n - n // 2]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
