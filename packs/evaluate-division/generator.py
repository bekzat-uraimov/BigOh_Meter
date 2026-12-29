import random


def make(n, R):
    names = [chr(97 + i) for i in range(n + 1)]
    val = {x: 2.0 ** R.randint(-2, 2) for x in names}
    eq = [[names[i], names[i + 1]] for i in range(n) if n > 10 or R.random() < .8] or [["a", "b"]]
    R.shuffle(eq)
    return [eq, [val[a] / val[b] for a, b in eq], [[R.choice(names), R.choice(names)] for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
