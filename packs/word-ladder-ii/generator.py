import itertools
import random


def make(n, R):
    if n < 20:
        pool = [a + b for a in 'abc' for b in 'abc']
        pick = R.sample(pool, min(n + 1, 9))
        return [pick[0], pick[-1], pick[1:]]
    words = [''.join(p) for p in itertools.product('abcdefgh', repeat=3)][1:n + 1]
    return ['aaa', words[-1], words]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
