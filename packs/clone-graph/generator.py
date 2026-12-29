import random


def make(n, R):
    adj = [set() for _ in range(n)]
    for i in range(1, n):
        j = R.randrange(i); adj[i].add(j + 1); adj[j].add(i + 1)
    for _ in range(n * 5):
        a, b = R.randrange(n), R.randrange(n)
        if a != b:
            adj[a].add(b + 1); adj[b].add(a + 1)
    return [[sorted(s) for s in adj]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [[[]], [[]]] + [small(seed) for seed in range(40)]
