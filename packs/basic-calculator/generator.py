import random


def make(n, R):
    if n < 20:
        out, d = [], 0
        for _ in range(n):
            while R.random() < .4:
                out.append('('); d += 1
            out.append(str(R.randint(0, 30)))
            while d and R.random() < .4:
                out.append(')'); d -= 1
            out.append(R.choice([' + ', '-']))
        return [''.join(out) + '7' + ')' * d]
    return ['(1+2)-' * (n // 6) + '5']


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
