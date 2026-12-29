import random


def make(n, R):
    a = R.sample(range(1001), n)
    if n > 20:
        return [a, a[::-1]]
    if R.random() < .5:
        return [a, R.sample(a, n)]
    st, out, i = [], [], 0
    while len(out) < n:
        if i < n and (not st or R.random() < .5):
            st.append(a[i])
            i += 1
        else:
            out.append(st.pop())
    return [a, out]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
