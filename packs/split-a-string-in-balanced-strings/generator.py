import random


def make(n, R):
    return [''.join(R.choice(['LR', 'RL', 'LLRR', 'RLLR']) for _ in range(n))] if n < 20 else ['L' * (n // 2) + 'R' * (n // 2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
