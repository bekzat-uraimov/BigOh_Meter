import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    ops, args = ["WordDictionary"], [[]]
    for i in range(n):
        add = i < n // 2 if n > 20 else R.random() < .5
        w = list(word(R, R.randint(1, 3) if n < 20 else 10, 'ab' if n < 20 else 'abcdefgh'))
        if not add:
            for _ in range(R.randint(0, 2)):
                w[R.randrange(len(w))] = '.'
        ops.append("addWord" if add else "search"); args.append([''.join(w)])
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
