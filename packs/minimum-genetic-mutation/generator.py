import itertools
import random


def make(n, R):
    pool = [''.join(p) + 'AAAAA' for p in itertools.product('ACG', repeat=3)]
    if n < 10:
        pick = R.sample(pool, n + 1)
        return [pick[0], R.choice(pool[1:]) if R.random() < .3 else pick[-1], pick[1:]]
    return ['AAAAAAAA', 'CCCAAAAA', ['CAAAAAAA', 'ACAAAAAA', 'AACAAAAA', 'CCAAAAAA', 'CACAAAAA', 'ACCAAAAA', 'CCCAAAAA', 'GAAAAAAA', 'AGAAAAAA', 'GGAAAAAA']]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
