"""Per-problem corrections applied on top of the imported data."""
import overrides_popular as popular

GRID = """def make(n, R):
    side = math.isqrt(n)
"""

# Replacement input makers. Everything else uses the imported make().
MAKE = {
    # No triple of odd numbers sums to zero, so the timing input never exits early or fills the output.
    15: """def make(n, R):
    if n < 20:
        return [ints(R, n + 2, -4, 4)]
    return [[2 * x + 1 for x in ints(R, n, -50000, 49999)]]""",
    14: """def make(n, R):
    if n < 20:
        return [[word(R, R.randint(0, 4), 'ab') for _ in range(n)]]
    return [['a' * 100 for _ in range(n)]]""",
    57: """def make(n, R):
    a = [[4 * i, 4 * i + R.randint(0, 3)] for i in range(n)]
    x, wide = (R.randint(0, 4 * n), R.randint(0, 2 * n)) if n < 20 else (n, 2 * n)
    return [a, [x, x + wide]]""",
    63: """def make(n, R):
    if n < 6:
        return [[[int(R.random() < .2) for _ in range(4)] for _ in range(n)]]
    return [[[0] * n for _ in range(n)]]""",
    69: "def make(n, R):\n    return [R.randint(0, 200) if n < 20 else n]",
    6: "def make(n, R):\n    return [word(R, n, 'abcXYZ,.'), R.randint(1, 5) if n < 20 else n // 2]",
    82: """def make(n, R):
    if n < 20:
        return [sorted(ints(R, n, 0, 6))]
    return [[i // 2 - 100 for i in range(n)]]""",
    # Two groups of words with no path between them, so both searches see everything.
    127: """def make(n, R):
    if n < 20:
        pool = [a + b for a in 'abc' for b in 'abc']
        pick = R.sample(pool, min(n + 1, 9))
        return [pick[0], R.choice(pool[:1] + pick[1:]) if pick[0] != 'aa' else pick[-1], pick[1:]]
    left, right = ([''.join(p) for p in itertools.product(abc, repeat=4)] for abc in ('abcdefghij', 'klmnopqrst'))
    return [left[0], right[0], left[1:n // 2 + 1] + right[:n - n // 2]]""",
    17: "def make(n, R):\n    return [word(R, n, '23456789') if n < 2 else '7979'[:n]]",
    46: "def make(n, R):\n    return [R.sample(range(-10, 11), min(n, 6))]",
    22: "def make(n, R):\n    return [n]",
    101: """def make(n, R):
    if n < 20:
        return [R.choice([rtree(R, n, 0, 1), [1, 2, 2], [1, 2, 2, 3, None, None, 3]])]
    return [[1] * n]""",
    54: GRID + """    if side < 4:
        side, wide = R.randint(1, 5), R.randint(1, 5)
        return [grid(R, side, wide, -100, 100)]
    return [grid(R, side, side, -100, 100)]""",
    48: GRID + "    side = max(side, R.randint(1, 4)) if n < 20 else side\n    return [grid(R, side, side, -1000, 1000)]",
    73: GRID + "    return [grid(R, n, R.randint(1, 5), 0, 4) if n < 20 else grid(R, side, side, 0, 4)]",
    289: GRID + "    return [grid(R, n, R.randint(1, 5), 0, 1) if n < 20 else grid(R, side, side, 0, 1)]",
    200: GRID + """    if n < 20:
        return [[[R.choice('01') for _ in range(n)] for _ in range(n)]]
    return [[[R.choice('0111') for _ in range(side)] for _ in range(side)]]""",
    130: GRID + """    if n < 20:
        return [[[R.choice('XO') for _ in range(n)] for _ in range(n)]]
    return [[[R.choice('XOOO') for _ in range(side)] for _ in range(side)]]""",
    221: GRID + """    if n < 20:
        return [[[R.choice('0111') for _ in range(n)] for _ in range(n)]]
    return [[['1'] * side for _ in range(side)]]""",
    427: GRID + "    side = R.choice([1, 2, 4]) if n < 20 else side\n    return [grid01(R, side)]",
    909: GRID + """    side, jumps = (max(n, 2), .4) if n < 20 else (side, 0)
    b = [[R.randint(1, side * side) if R.random() < jumps else -1 for _ in range(side)] for _ in range(side)]
    b[side - 1][0] = -1
    b[0][0 if side % 2 == 0 else side - 1] = -1
    return [b]""",
    74: GRID + """    wide, step = (R.randint(1, 5), 2) if n < 20 else (side, 1)
    side = n if n < 20 else side
    matrix = [[step * (i * wide + j) for j in range(wide)] for i in range(side)]
    return [matrix, R.randint(-1, 2 * side * wide) if n < 20 else side * wide]""",
    79: GRID + """    if n < 20:
        return [[[R.choice('AB') for _ in range(3)] for _ in range(3)], word(R, R.randint(1, 6), 'AB')]
    b = [['A'] * side for _ in range(side)]
    b[0][0] = 'B'
    return [b, 'A' * 9 + 'BB']""",
    212: """def make(n, R):
    if n < 20:
        return [[[R.choice('ab') for _ in range(3)] for _ in range(3)], sorted({word(R, R.randint(1, 5), 'ab') for _ in range(n)})]
    return [[[R.choice('abcd') for _ in range(8)] for _ in range(8)], sorted({word(R, 10, 'abcd') for _ in range(n)})]""",
}
EXTRA_HELPERS = {427: "def grid01(R, side):\n    return [[R.choice([0, 1, 1, 1]) for _ in range(side)] for _ in range(side)]"}

# Where the imported make() switches from tiny random inputs to timing inputs.
THRESHOLD = {139: ("n < 20", "n < 10"), 322: ("n < 20", "n < 10"), 64: ("n < 9", "n < 6"),
             97: ("n < 9", "n < 7"), 72: ("n < 7", "n < 5"), 19: ("n < 20", "n < 9"), 77: ("n < 10", "n < 9")}
SMALL_MAX = {64: 5, 63: 5, 97: 6, 72: 4, 17: 4, 46: 5, 22: 5, 52: 6, 77: 7}

# sizes, largest size for the slower solution
SIZES = {
    1: ([100, 300, 1000, 3000, 10000], 1000),
    88: ([25, 50, 100], 100), 27: ([25, 50, 100], 100), 2: ([25, 50, 100], 100), 21: ([12, 25, 50], 50),
    100: ([25, 50, 100], 100), 226: ([25, 50, 100], 100), 199: ([25, 50, 100], 100), 133: ([25, 50, 100], 100),
    66: ([25, 50, 100], 100), 86: ([50, 100, 200], 200),
    48: ([25, 100, 400], 400),
    289: ([36, 144, 625], 625), 909: ([36, 100, 400], 400), 427: ([256, 1024, 4096], 4096),
    74: ([625, 2500, 10000], 10000), 101: ([127, 255, 511], 511), 77: ([10, 13, 16, 20], 16), 46: ([4, 5, 6], 6),
    39: ([20, 22, 24, 32, 40], 24), 52: ([6, 7, 8, 9], 8), 22: ([4, 5, 6, 7, 8], 7),
    70: ([14, 17, 20, 32, 45], 20), 198: ([14, 17, 20, 50, 100], 20), 139: ([12, 14, 16, 75, 150, 300], 16),
    322: ([12, 15, 18, 1000, 3000, 10000], 18), 120: ([10, 12, 14, 50, 100, 200], 14),
    64: ([6, 7, 8, 50, 100, 200], 8), 63: ([6, 7, 8, 30, 60, 100], 8), 97: ([7, 8, 9, 30, 60, 100], 9),
    72: ([5, 6, 7, 300, 400, 500], 7), 172: ([300, 1000, 3000, 10000], 3000),
    69: ([10**5, 10**7, 2**31 - 1], 2**31 - 1), 50: ([2000, 20000, 200000, 2**31 - 1], 200000),
    201: ([2000, 20000, 200000, 2**30 - 1], 200000), 222: ([5000, 16000, 50000], 50000),
    15: ([30, 60, 120, 700, 1000], 120), 45: ([250, 500, 1000, 3000, 10000], 1000),
    290: ([75, 150, 300], 300), 82: ([75, 150, 300], 300), 61: ([125, 250, 500], 500), 92: ([125, 250, 500], 500),
    373: ([55, 110, 220, 1500, 10000], 220), 14: ([25, 50, 100, 200], 100), 224: ([30000, 60000, 120000, 299994], 120000),
    67: ([150, 300, 600, 2500, 10000], 600), 151: ([600, 1200, 2400, 9999], 2400),
    125: ([150, 300, 600, 11000, 199998], 600), 200: ([400, 800, 1600, 11000, 69000], 1600),
    76: ([300, 600, 1200, 11000, 100000], 1200),
    150: ([341, 681, 1401, 3701, 9997], 1401), 212: ([100, 300, 1000], 1000),
}

# One input size only, with the reason no growth can be measured.
FIXED = {
    17: (4, "The input is at most 4 digits."),
    19: (30, "The list has at most 30 nodes."),
    54: (100, "The matrix has at most 100 cells."),
    228: (20, "The list has at most 20 numbers."),
    399: (20, "There are at most 20 equations."),
    13: (3999, "The input is at most 15 characters."),
    12: (3999, "The input is a single number up to 3999."),
    36: (81, "The board is always 9 by 9."),
    433: (10, "The bank holds at most 10 genes."),
    79: (25, "The board is at most 6 by 6."),
    202: (2**31 - 1, "The input is a single number."),
    190: (2**31 - 2, "The input is a single 32-bit number."),
    191: (2**30, "The input is a single 32-bit number."),
    9: (2147447412, "The input is a single number of at most 10 digits."),
}

NO_FORMULA = {39: "The number of combinations does not follow a simple formula."}

IDEA = {
    (124, "fast"): "Pass the best downward path up, and update the best bend on the way.",
    (53, "fast"): "Kadane: restart when the running sum is negative. The slice copies the list.",
    (46, "slow"): "Try every value at every place and keep the orders without repeats.",
    (2, "slow"): "Walk from the head again for every digit.",
    (67, "slow"): "Work out the carry into every digit from scratch.",
    (151, "slow"): "Split the whole text again for every word.",
    (125, "slow"): "Count from the start of the text to find every letter.",
    (21, "slow"): "Insert each node by walking from the head.",
    (27, "slow"): "Shift the rest of the list after every match.",
    (66, "slow"): "For each digit, check again whether only nines follow.",
    (226, "slow"): "Collect each depth again from the root, then swap.",
    (200, "slow"): "Flood fill, but keep visited cells in a list and search it.",
    (98, "slow"): "At each node, walk both subtrees and check every value.",
}

# Replacement tiny inputs, for problems where make() is not varied enough at small sizes.
SMALL = {17: "[word(R, R.randint(0, 3), '23456789')]"}

# Our own inputs for branches that random small inputs do not reach.
EDGE = {
    9: [[-454], [-3]],
    1491: [[[5000, 2000, 9000, 4000]], [[7000, 3000, 1000]]],
    133: [[[]]],
    138: [[[]]],
    846: [[[4, 5, 6, 9], 3]],
    23: [[[]], [[[], []]]],
    61: [[[], 2]],
    167: [[[-4, 1, 3, 50], -1]],
    242: [["abc", "ab"]],
    125: [["No lemon?"], ["...!"], ["7, x 7"]],
}

# Stored cases the slower solution cannot finish. Only check_expected.py reads those.
SKIP_KNOWN = {201: [[1, 2147483647]]}

COST = {(45, "slow"): "n*(n/2 - n**2/6000)"}

CUSTOM = {
    "same_prefix": """def same_prefix(args, got, want):
    return got[0] == want[0] and sorted(got[1]) == sorted(want[1])""",
    "valid_random": """def valid_random(args, got, want):
    held = set()
    for op, call, a, b in zip(*args, got, want):
        if op == 'getRandom':
            if a not in held:
                return False
        elif a != b:
            return False
        elif op == 'insert':
            held.add(call[0])
        elif op == 'remove':
            held.discard(call[0])
    return len(got) == len(want)""",
    "valid_start": """def valid_start(args, got, want):
    gas, cost = args
    if got == want:
        return True
    if want == -1 or not 0 <= got < len(gas):
        return False
    tank = 0
    for i in range(got, got + len(gas)):
        tank += gas[i % len(gas)] - cost[i % len(gas)]
        if tank < 0:
            return False
    return True""",
    "valid_window": """def valid_window(args, got, want):
    s, t = args
    return len(got) == len(want) and got in s and (not want or not Counter(t) - Counter(got))""",
    "valid_order": """def valid_order(args, got, want):
    count, pairs = args
    if not want:
        return not got
    place = {c: i for i, c in enumerate(got)}
    return sorted(got) == list(range(count)) and all(place[b] < place[a] for a, b in pairs)""",
    "balanced_bst": """def balanced_bst(args, got, want):
    nodes = iter(got)
    root = [next(nodes), None, None]
    queue = [root]
    for node in queue:
        for side in (1, 2):
            v = next(nodes, None)
            if v is not None:
                node[side] = [v, None, None]
                queue.append(node[side])
    seen = []
    def height(t):
        if t is None:
            return 0
        a = height(t[1])
        seen.append(t[0])
        b = height(t[2])
        return max(a, b) + 1 if a >= 0 and b >= 0 and abs(a - b) < 2 else -1
    return height(root) > 0 and seen == args[0]""",
    "is_peak": """def is_peak(args, got, want):
    a = [-math.inf, *args[0], -math.inf]
    return 0 <= got < len(args[0]) and a[got] < a[got + 1] > a[got + 2]""",
    "same_sums": """def same_sums(args, got, want):
    a, b, k = args
    left, right = Counter(a), Counter(b)
    used = Counter(map(tuple, got))
    return (sorted(map(sum, got)) == sorted(map(sum, want))
            and all(n <= left[x] * right[y] for (x, y), n in used.items()))""",
    "valid_palindrome": """def valid_palindrome(args, got, want):
    return len(got) == len(want) and got == got[::-1] and got in args[0]""",
}

for name in ("MAKE", "THRESHOLD", "SMALL_MAX", "SIZES", "FIXED", "NO_FORMULA", "CUSTOM", "SKIP_KNOWN", "IDEA"):
    mine, more = globals()[name], getattr(popular, name)
    assert not mine.keys() & more.keys(), name
    mine.update(more)
