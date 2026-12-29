import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n < 7:
        a, b, s = word(R, n, 'ab'), word(R, n, 'ab'), ''
        i = j = 0
        while i + j < 2 * n:
            if j == n or (i < n and R.random() < .5):
                s += a[i]; i += 1
            else:
                s += b[j]; j += 1
        return [a, b, s if R.random() < .7 else word(R, 2 * n, 'ab')]
    return ['a' * n, 'a' * n, 'a' * (2 * n - 1) + 'b']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 6), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
