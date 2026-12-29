import random


def make(n, R):
    if n < 20:
        s = 'a'
        for _ in range(n % 5):
            s = R.choice([s + 'b', str(R.randint(1, 4)) + '[' + s + ']', 'c' + s + '2[d]'])
        return [s]
    return ['2[' * 5 + 'abc3[d]' + ']' * 5 + '11[x]']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
