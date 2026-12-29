import random


def word(R, n, letters):
    return ''.join(R.choice(letters) for _ in range(n))


def make(n, R):
    return [word(R, n, '()ab') if n < 20 else ')' * (n // 2) + '(' * (n // 2)]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def fewest_removed(args, got, want):
    letters, depth = iter(args[0]), 0
    for c in got:
        depth += (c == '(') - (c == ')')
        if depth < 0 or c not in letters:
            return False
    return depth == 0 and len(got) == len(want)
