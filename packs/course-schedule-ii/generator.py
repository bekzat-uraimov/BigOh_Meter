import random


def make(n, R):
    if n < 20:
        return [n + 1, [list(p) for p in {tuple(R.sample(range(n + 1), 2)) for _ in range(n)}]]
    return [n, [[i + 1, i] for i in range(n - 1)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def valid_order(args, got, want):
    count, pairs = args
    if not want:
        return not got
    place = {c: i for i, c in enumerate(got)}
    return sorted(got) == list(range(count)) and all(place[b] < place[a] for a, b in pairs)
