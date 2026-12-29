import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 20:
        return [[['Ann'] + sorted({word(R, 1, 'abcdefgh') + '@x.co' for _ in range(R.randint(1, 3))}) for _ in range(n)]]
    return [[['Ann', 'u' + str(i) + '@x.co', 'u' + str(i + 1 if i % 5 else i) + 'b@x.co'] for i in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
