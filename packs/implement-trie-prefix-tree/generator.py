import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    ops, args = ["Trie"], [[]]
    for i in range(n):
        ops.append("insert" if n > 20 and i < n // 2 else R.choice(["insert", "search", "startsWith"]))
        args.append([word(R, R.randint(1, 3) if n < 20 else 12, 'ab' if n < 20 else 'abcdefgh')])
    return [ops, args]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
