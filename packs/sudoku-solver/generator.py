import random


def make(n, R):
    if n > 20:
        s = '2.9......671..8.2..4..5.1...37.2...69241....3......49.78....2.1.127...4...3....7.'
        return [[list(s[i:i + 9]) for i in range(0, 81, 9)]]
    g = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    for k in R.sample(range(9), 3):
        for c in range(R.randint(1, 8)):
            g[k][c] = '.'
    return [g]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]


def solved_board(args, got, want):
    digits = sorted('123456789')
    boxes = [[got[r + i][c + j] for i in range(3) for j in range(3)] for r in (0, 3, 6) for c in (0, 3, 6)]
    kept = all(a in ('.', b) for old, new in zip(args[0], got) for a, b in zip(old, new))
    return kept and all(sorted(line) == digits for line in [*got, *zip(*got), *boxes])
