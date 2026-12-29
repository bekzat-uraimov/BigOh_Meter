import random
import string


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    s = string.ascii_lowercase
    return [s[:R.randint(20, 26)] + word(R, n, 'xyz') if n < 20 else s + 'a' * (n - 26)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
