import random


def make(n, R):
    if n > 20:
        return [['1'] * (n // 2 + 1) + ['+', '-'] * (n // 4)]
    out, st = [], []
    for _ in range(n):
        x = R.randint(-9, 9); out.append(str(x)); st.append(x)
        while len(st) > 1 and R.random() < .5:
            b, a = st.pop(), st.pop(); op = R.choice('+-*/' if b else '+-*')
            st.append(a + b if op == '+' else a - b if op == '-' else a * b if op == '*' else int(a / b)); out.append(op)
    return [out + ['+'] * (len(st) - 1)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
