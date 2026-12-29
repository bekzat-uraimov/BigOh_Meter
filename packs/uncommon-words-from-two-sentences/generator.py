import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    if n > 20:
        return [' '.join(a + b for a in 'abcdefg' for b in 'hijklmnopq')[:n].strip(), ' '.join(a + b for a in 'rstuvwx' for b in 'hijklmnopq')[:n].strip()]
    return [' '.join(word(R, 1, 'abcdef') for _ in range(n)), ' '.join(word(R, 1, 'abcdef') for _ in range(n))]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
