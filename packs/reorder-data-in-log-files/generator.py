import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [['id' + str(i) + ' ' + (word(R, 2, 'ab') + ' ' + word(R, 2, 'ab') if R.random() < .7 else str(R.randint(1, 99)) + ' 5') for i in R.sample(range(n), n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
