import random


def make(n, R):
    if n < 7:
        names = ['JFK', 'AAA', 'BBB', 'CCC']
        cur, t = 'JFK', []
        for _ in range(n):
            nxt = R.choice([x for x in names if x != cur])
            t.append([cur, nxt])
            cur = nxt
        R.shuffle(t)
        return [t]
    loops = (n - 3) // 2
    return [[['JFK', 'AAA'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK']] + [['AAA', 'BBB'], ['BBB', 'AAA']] * loops]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 6), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
