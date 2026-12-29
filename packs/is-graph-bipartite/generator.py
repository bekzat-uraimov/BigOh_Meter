import random


def make(n, R):
    adj = [set() for _ in range(n)]
    if n > 8:
        for i in range(n):
            j = (i + 1) % (n - 1 if i == n - 2 else n)
            if i < n - 1:
                adj[i].add(j); adj[j].add(i)
        return [[sorted(s) for s in adj]]
    for _ in range(n):
        a, b = R.randrange(n), R.randrange(n)
        if a != b:
            adj[a].add(b); adj[b].add(a)
    return [[sorted(s) for s in adj]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 7), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
