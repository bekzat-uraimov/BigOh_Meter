"""Corrections for the 388 popular problems. overrides.py merges these with its own."""

SINGLE = "The input is a single number."

MAKE = {
    # A board of our own: a shuffled full board, with cells removed while it had one solution.
    37: """def make(n, R):
    if n > 20:
        s = '2.9......671..8.2..4..5.1...37.2...69241....3......49.78....2.1.127...4...3....7.'
        return [[list(s[i:i + 9]) for i in range(0, 81, 9)]]
    g = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    for k in R.sample(range(9), 3):
        for c in range(R.randint(1, 8)):
            g[k][c] = '.'
    return [g]""",
    171: "def make(n, R):\n    return ['ZZZ' if n > 20 else word(R, R.randint(1, 2), string.ascii_uppercase)]",
    # The extra letter comes last, so a scan has to read everything.
    389: """def make(n, R):
    s = word(R, n, 'abcdef')
    if n > 20:
        return [s, s + 'z']
    t = list(s + R.choice('abcxyz'))
    R.shuffle(t)
    return [s, ''.join(t)]""",
    # Every customer is richer than all before, so the search ends at the last one.
    1672: """def make(n, R):
    if n < 20:
        return [grid(R, n, R.randint(1, 5), 1, 100)]
    side = math.isqrt(n)
    return [[[i + 1] * side for i in range(side)]]""",
    832: "def make(n, R):\n    side = math.isqrt(n) if n > 20 else n\n    return [grid(R, side, side, 0, 1)]",
    766: """def make(n, R):
    side, wide = (n, R.randint(1, 4)) if n < 20 else (math.isqrt(n), math.isqrt(n))
    g = [[(i - j) % 5 for j in range(wide)] for i in range(side)]
    if n < 20 and R.random() < .4:
        g[R.randrange(side)][R.randrange(wide)] = 9
    return [g]""",
    287: """def make(n, R):
    if n > 20:
        return [list(range(1, n)) + [n - 1]]
    a = list(range(1, n + 1))
    a.append(R.choice(a))
    R.shuffle(a)
    return [a]""",
    872: """def make(n, R):
    tree = rtree(R, n, 0, 1 if n < 20 else 200)
    return [tree, rtree(R, n, 0, 1) if n < 20 else tree]""",
    # 3 modulo 8 always needs three squares, so no search ends early.
    279: "def make(n, R):\n    return [R.randint(1, 200) if n < 20 else n - n % 8 + 3 - 8 * (n > 9990)]",
    347: """def make(n, R):
    d = R.randint(1, 5) if n < 20 else (math.isqrt(8 * n + 1) - 1) // 2
    a = [v for i in range(1, d + 1) for v in [i] * i]
    R.shuffle(a)
    return [a, R.randint(1, d)]""",
    763: """def make(n, R):
    if n < 20:
        return [''.join(sorted(word(R, n, 'abcd'))) if R.random() < .5 else word(R, n, 'abcd')]
    return ['a' + word(R, n - 2, 'bcdefghijklmnopqrstuvwxyz') + 'a']""",
    438: """def make(n, R):
    if n < 20:
        return [word(R, n, 'ab'), word(R, R.randint(1, 3), 'ab')]
    return [word(R, n, 'ab'), word(R, n // 2 - 1, 'ab') + 'z']""",
    # Rising bars keep the whole stack in use.
    84: "def make(n, R):\n    return [ints(R, n, 0, 9) if n < 20 else [10000 * i // n for i in range(n)]]",
    907: "def make(n, R):\n    return [ints(R, n, 1, 9) if n < 20 else list(range(1, n + 1))]",
    # Rows that differ only in the last value, so every comparison reads the whole row.
    2352: """def make(n, R):
    if n < 20:
        return [grid(R, min(n, 6), min(n, 6), 1, 2)]
    side = math.isqrt(n)
    return [[[1] * (side - 1) + [i + 1] for i in range(side)]]""",
    682: """def make(n, R):
    if n > 20:
        return [['5'] * (n // 2 + 1) + ['C'] * (n // 2 - 1)]
    out, d = [], 0
    for _ in range(n):
        op = R.choice([str(R.randint(-9, 9)), 'C', '+', 'D']) if d > 1 else '3'
        d += -1 if op == 'C' else 1
        out.append(op)
    return [out]""",
    2215: """def make(n, R):
    if n < 20:
        return [ints(R, n, -6, 6), ints(R, n, -6, 6)]
    return [list(range(n)), list(range(-n, 0))]""",
    1048: """def make(n, R):
    letters, longest = ('ab', 4) if n < 20 else ('abc', 9)
    return [sorted({word(R, R.randint(1, longest), letters) for _ in range(n if n < 20 else 3 * n)})[:n]]""",
    827: """def make(n, R):
    side = n if n < 6 else math.isqrt(n)
    return [[[R.choice([0, 1] if n < 6 else [0, 1, 1, 1]) for _ in range(side)] for _ in range(side)]]""",
    1768: "def make(n, R):\n    return [word(R, n, 'abc'), word(R, R.randint(1, n) if n < 20 else n, 'xyz')]",
    111: "def make(n, R):\n    return [rtree(R, n, -1000, 1000) if n < 20 else ints(R, n, -1000, 1000)]",
    1512: "def make(n, R):\n    return [ints(R, n, 1, 5 if n < 20 else 100)]",
    454: """def make(n, R):
    w = 5 if n < 9 else 2 ** 28
    return [ints(R, n, -w, w) for _ in range(4)]""",
    83: "def make(n, R):\n    return [sorted(ints(R, n, 0, 5) if n < 20 else R.sample(range(-100, 101), n))]",
    560: "def make(n, R):\n    return [ints(R, n, -3, 3) if n < 20 else ints(R, n, 1, 1000), R.randint(-3, 5)]",
    525: "def make(n, R):\n    return [ints(R, n, 0, 1) if n < 20 else [1] * n]",
    1337: """def make(n, R):
    side = n + 1 if n < 20 else math.isqrt(n)
    c = 5 if n < 20 else side
    return [[[1] * k + [0] * (c - k) for k in ints(R, side, 0, c)], R.randint(1, side) if n < 20 else side // 2]""",
    692: """def make(n, R):
    a = [word(R, 2 if n < 20 else 4, 'ab' if n < 20 else 'abcdefg') for _ in range(n)]
    return [a, R.randint(1, len(set(a))) if n < 20 else 10]""",
    929: """def make(n, R):
    letters, size = ('ab.+', 3) if n < 20 else ('ab.', 20)
    return [['a' + word(R, size, letters) + '@' + R.choice(['x', 'y']) + '.com' for _ in range(n)]]""",
    946: """def make(n, R):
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
    return [a, out]""",
    235: """def make(n, R):
    m = max(n, 2)
    return [bst(R, m)] + R.sample(range(0, 3 * m, 3), 2)""",
    160: """def make(n, R):
    tail = R.randint(0, 3) if n < 20 else n // 100
    values = R.sample(range(1, 100001), 2 * n + tail)
    return [[values[:n], values[n:2 * n if n > 20 else n + R.randint(1, n)], values[2 * n:]]]""",
    142: """def make(n, R):
    return [R.sample(range(-100000, 100001), n), R.randint(-1, n - 1) if n < 20 else n // 2]""",
    237: """def make(n, R):
    return [[R.sample(range(-1000, 1001), n + 1 if n < 20 else n), R.randrange(n) if n < 20 else 0]]""",
    31: "def make(n, R):\n    return [ints(R, n, 0, 4) if n < 6 else list(range(n, 0, -1))]",
    # Every pair of cities has one flight, so the number of routes doubles with each city.
    787: """def make(n, R):
    m = n + 1 if n < 9 else n
    flights = [[a, b, R.randint(1, 100)] for a in range(m) for b in range(a + 1, m) if n > 8 or R.random() < .7]
    return [m, flights, 0, m - 1, R.randint(0, m - 1) if n < 9 else m - 2]""",
    # The first ticket in order leads away from a loop that must be used first.
    332: """def make(n, R):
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
    return [[['JFK', 'AAA'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK']] + [['AAA', 'BBB'], ['BBB', 'AAA']] * loops]""",
    337: "def make(n, R):\n    return [rtree(R, n, 0, 100) if n < 20 else ints(R, n, 0, 100)]",
    377: """def make(n, R):
    if n < 15:
        return [R.sample(range(1, 9), R.randint(1, 3)), R.randint(1, 12)]
    return [[1, 2, 5] if n < 100 else list(range(n // 4, n // 4 + 50)), n]""",
    516: "def make(n, R):\n    return ['abcdefghijklmnop'[:n] if 10 < n < 17 else word(R, n, 'abc' if n < 20 else string.ascii_lowercase)]",
    51: "def make(n, R):\n    return [n]",
    95: "def make(n, R):\n    return [n]",
    47: "def make(n, R):\n    return [ints(R, n, 0, 3) if n < 5 else R.sample(range(-10, 11), n)]",
    90: "def make(n, R):\n    return [ints(R, n, -2, 2) if n < 6 else R.sample(range(-10, 11), n)]",
    131: "def make(n, R):\n    return [word(R, n, 'ab') if n < 9 else 'a' * n]",
    784: "def make(n, R):\n    return [word(R, n, 'aB12') if n < 8 else word(R, n, 'abcDEF')]",
    93: "def make(n, R):\n    return [word(R, n + 2, '0125') if n < 12 else '1' * n]",
    494: """def make(n, R):
    if n < 9:
        return [ints(R, n, 0, 3), R.randint(-3, 5)]
    return [[50] * n, 50 * (n % 2)]""",
    115: """def make(n, R):
    if n < 12:
        return [word(R, n, 'ab'), word(R, R.randint(1, 4), 'ab')]
    return ['a' * n, 'a' * (n // 2)] if n < 20 else ['a' * (n // 2) + 'b' * (n // 2), 'b' + 'a' * (n // 2)]""",
    132: "def make(n, R):\n    return [word(R, n, 'ab') if n < 9 else 'a' * (n - 1) + 'b']",
    241: """def make(n, R):
    return [''.join(str(R.randint(0, 9)) + R.choice('+-*') for _ in range(n - 1)) + str(R.randint(0, 9))]""",
    1155: """def make(n, R):
    return [R.randint(1, 4), R.randint(1, 5), R.randint(1, 12)] if n < 4 else [n, 6, 7 * n // 2]""",
    368: """def make(n, R):
    if n < 9:
        return [R.sample(range(1, 25), n)]
    return [[2 ** i for i in range(n)] if n < 20 else list(range(1, n + 1))]""",
    740: "def make(n, R):\n    return [ints(R, n, 1, 9) if n < 9 else list(range(1, n + 1))]",
    518: """def make(n, R):
    return [R.randint(0, 15), R.sample(range(1, 9), R.randint(1, 4))] if n < 20 else [n, [1, 2, 5, 10, 25]]""",
    819: """def make(n, R):
    k = n if n < 20 else n // 8
    a = [word(R, 2 if n < 20 else 4, 'abA') for _ in range(k)] + ['Win'] * (k + 1 if n < 20 else k // 4 + 5)
    R.shuffle(a)
    return [''.join(w + R.choice([' ', ', ', '. ']) for w in a) + 'win', ['ab', 'zz']]""",
    1207: """def make(n, R):
    if n < 20:
        return [ints(R, n, 0, 3)]
    kinds = (math.isqrt(8 * n + 1) - 1) // 2
    return [[i for i in range(kinds) for _ in range(i + 1)]]""",
    1346: "def make(n, R):\n    return [ints(R, n + 1, -9, 9) if n < 20 else list(range(501, 501 + n))]",
    1614: """def make(n, R):
    if n < 20:
        return [''.join(R.choice(['1', '+', '(2)', '((3))', '(1+(4))']) for _ in range(n))]
    return ['(' * (n // 2 - 1) + '1' + ')' * (n // 2 - 1)]""",
    572: """def make(n, R):
    if n < 20:
        return [rtree(R, n, 0, 1), rtree(R, R.randint(1, 3), 0, 1)]
    return [[1] + [1, None] * (n - 1), [1] + [1, None] * (n // 2 - 2) + [2]]""",
    304: """def make(n, R):
    side, q = n if n < 20 else math.isqrt(n), []
    for _ in range(n):
        a, b = sorted([R.randrange(side), R.randrange(side)])
        c, d = sorted([R.randrange(side), R.randrange(side)])
        q.append([a, c, b, d])
    return [["NumMatrix"] + ["sumRegion"] * n, [[grid(R, side, side, -9, 9)]] + q]""",
    622: """def make(n, R):
    size = R.randint(1, 4) if n < 20 else n // 3
    ops, args = ["MyCircularQueue"], [[size]]
    for i in range(n):
        op = R.choice(["enQueue", "enQueue", "deQueue", "Front", "Rear", "isEmpty", "isFull"]) if n < 20 or i > size else "enQueue"
        ops.append(op); args.append([R.randint(0, 1000)] if op == "enQueue" else [])
    return [ops, args]""",
    707: """def make(n, R):
    ops, args = ["MyLinkedList"], [[]]
    for i in range(n):
        op = R.choice(["addAtHead", "addAtTail", "addAtTail", "addAtIndex", "get", "deleteAtIndex"]) if n < 20 or i > n // 2 else "addAtTail"
        k = R.randint(0, 4 if n < 20 else n // 2)
        ops.append(op)
        args.append([R.randint(0, 99)] if op in ("addAtHead", "addAtTail") else [k, R.randint(0, 99)] if op == "addAtIndex" else [k])
    return [ops, args]""",
    # 3 modulo 4 is never a sum of two squares, so the search always runs to the end.
    633: "def make(n, R):\n    return [R.randint(0, 200) if n < 20 else n - n % 4 + 3]",
    367: "def make(n, R):\n    return [R.randint(1, 100) if n < 20 else n]",
    1492: "def make(n, R):\n    m = R.randint(1, 60) if n < 20 else n\n    return [m, R.randint(1, min(m, 8)) if n < 20 else m]",
    507: "def make(n, R):\n    return [R.choice([6, 28, 496, R.randint(1, 600)]) if n < 20 else n]",
}

# Where make() switches from tiny random inputs to timing inputs.
THRESHOLD = {
    1539: ("else 1000", "else n"),
    1011: ("max(2, n // 100)", "max(2, n // 10)"),
    227: ("(n // 8)", "((n - 1) // 8)"), 18: ("n < 20", "n < 9"),
    746: ("n < 20", "n < 9"), 91: ("n < 20", "n < 9"), 343: ("n < 16", "n < 9"), 416: ("n < 18", "n < 10"),
    785: ("n > 10", "n > 8"), 797: ("n > 14", "n > 6"), 10: ("n < 12", "n < 8"), 140: ("n < 13", "n < 9"),
    1143: ("n < 9", "n < 7"), 583: ("n < 9", "n < 7"), 62: ("n < 9", "n < 7"), 678: ("n < 20", "n < 9"),
    312: ("min(n, 6) if n < 8", "min(n, 5) if n < 6"), 1423: ("n < 14", "n < 9"), 931: ("min(n, 6) if n < 9 else n, min(n, 6) if n < 9 else n", "n, n"),
    329: ("n < 9", "n < 6"), 44: ("n < 16", "n < 9"),
}

SMALL_MAX = {
    95: 5, 51: 6, 47: 6, 241: 5, 332: 6, 312: 5, 787: 7, 785: 7, 1143: 6, 583: 6, 62: 6, 368: 8, 518: 8, 10: 7, 44: 8,
    16: 8, 18: 6, 454: 4, 797: 8, 78: 6, 90: 6, 93: 8, 1155: 3, 377: 8, 96: 7,
}

# sizes, largest size for the slower solution
SIZES = {
    415: ([150, 300, 600, 2500, 10000], 600),
    844: ([50, 100, 200], 200),
    606: ([250, 500, 1000, 3000, 10000], 1000),
    622: ([375, 750, 1500, 3000], 1500),
    389: ([250, 500, 1000], 1000),
    341: ([120, 250, 500], 500),
    1539: ([125, 250, 500, 1000], 500),
    860: ([175, 350, 700, 8000, 100000], 700),
    1422: ([125, 250, 500], 500),
    819: ([400, 700, 1000], 1000),
    647: ([30, 60, 120, 500, 1000], 120),
    763: ([125, 250, 500], 500),
    657: ([150, 300, 600, 3500, 20000], 600),
    1470: ([125, 250, 500], 500),
    1221: ([250, 500, 1000], 1000),
    443: ([500, 1000, 2000], 2000),
    347: ([500, 1000, 2000, 15000, 100000], 2000),
    1207: ([250, 500, 1000], 1000),
    1011: ([50, 100, 200, 5000, 50000], 200),
    1295: ([25, 50, 100, 500], 100),
    701: ([100, 1000, 10000], 10000),
    1903: ([25000, 50000, 100000], 100000),
    2390: ([25000, 50000, 100000], 100000),
    344: ([500, 1000, 2000, 14000, 100000], 2000),
    386: ([500, 1000, 1500, 9000, 50000], 1500),
    867: ([400, 900, 1600, 4900, 14400], 1600),
    315: ([500, 1000, 2000, 14000, 100000], 2000),
    1971: ([75, 300, 1200, 15000, 200000], 1200),
    733: ([225, 625, 2500], 2500),
    89: ([8, 9, 10, 13, 16], 10),
    350: ([80, 170, 340], 340),
   
   
    718: ([30, 60, 120, 300, 500, 800], 120),
   
    1249: ([600, 1200, 2400, 15000, 100000], 2400),
    743: ([21, 40, 77], 77),
    435: ([60, 120, 240, 2400, 25000], 240),
    1512: ([21, 42, 84], 84),
    118: ([15, 22, 30], 30),
    316: ([500, 1000, 2000, 4500, 10000], 2000),
    1268: ([100, 200, 400, 1000], 400),
    709: ([30, 60, 100], 100),
    841: ([75, 300, 1000], 1000), 116: ([255, 1023, 4095], 4095), 18: ([10, 20, 40, 100, 200], 40),
    454: ([10, 14, 20, 60, 120, 200], 20), 83: ([50, 100, 200], 200), 1930: ([300, 600, 1000, 10000, 100000], 1000),
   
    1672: ([144, 625, 2500], 2500), 463: ([144, 324, 625, 2500, 10000], 625), 695: ([144, 324, 625, 2500], 625),
    31: ([6, 7, 8, 50, 100], 8), 1423: ([10, 12, 14, 1000, 10000, 100000], 14), 96: ([8, 9, 10, 15, 19], 10),
    119: ([10, 12, 14, 24, 33], 14), 1137: ([14, 16, 18, 28, 37], 18),
    746: ([14, 17, 20, 300, 1000], 20), 91: ([14, 17, 20, 50, 100], 20), 213: ([14, 17, 20, 50, 100], 20),
    343: ([12, 14, 16, 36, 58], 16), 416: ([14, 16, 18, 100, 200], 18), 494: ([10, 12, 14, 17, 20], 14),
    518: ([40, 50, 60, 1000, 2500, 5000], 60), 377: ([18, 20, 22, 250, 500, 1000], 22), 309: ([14, 17, 20, 1000, 5000], 20),
    516: ([12, 14, 16, 200, 400, 800], 16), 931: ([49, 64, 81, 900, 2500, 10000], 81),
    
    10: ([8, 10, 12, 16, 20], 12), 44: ([12, 14, 16, 250, 500, 1000], 16),
    115: ([12, 14, 16, 200, 400, 800], 16), 132: ([12, 14, 16, 300, 600, 1200], 16),
    1155: ([4, 5, 6, 10, 20, 30], 6), 368: ([10, 12, 14, 250, 500, 1000], 14), 740: ([12, 14, 16, 1000, 3000, 10000], 16),
    1143: ([7, 8, 9, 200, 400, 800], 9), 583: ([7, 8, 9, 125, 250, 500], 9),
    312: ([6, 7, 8, 40, 80, 160], 8), 678: ([16, 18, 20, 50, 100], 20), 983: ([28, 34, 40, 150, 365], 40),
    337: ([127, 255, 511, 2047, 8191], 511), 787: ([10, 12, 14, 30, 50, 80], 14), 785: ([12, 14, 16, 50, 100], 16),
    329: ([36, 49, 64, 900, 2500, 10000], 64), 140: ([9, 11, 13, 16, 20], 13), 332: ([9, 11, 13, 75, 151, 299], 13),
    441: ([10**5, 10**7, 2**31 - 1], 2**31 - 1), 367: ([10**5, 10**7, 2**31 - 1], 2**31 - 1),
    633: ([250000, 500000, 1000000, 50000000, 2**31 - 4], 1000000), 292: ([50000, 100000, 200000, 10**7, 2**31 - 1], 200000),
    278: ([25000, 50000, 100000, 10**7, 2**31 - 1], 100000), 374: ([25000, 50000, 100000, 10**7, 2**31 - 1], 100000),
    168: ([5000, 10000, 20000, 10**7, 2**31 - 1], 20000), 1523: ([25000, 50000, 100000, 10**7, 10**9], 100000),
    29: ([25000, 50000, 100000, 10**7, 2**31 - 1], 100000), 371: ([250, 500, 1000], 1000), 1492: ([250, 500, 1000], 1000),
    507: ([25000, 50000, 100000, 10**6, 10**8], 100000), 875: ([25, 50, 100, 2500, 5000, 10000], 100),
    1283: ([25, 50, 100, 2500, 10000, 40000], 100),
    304: ([400, 800, 1600, 10000], 1600),
    707: ([500, 1000, 2000], 2000), 1346: ([125, 250, 500], 500),
    572: ([500, 1000, 2000], 2000),
}

IDEA = {
    (415, "slow"): "Work out the carry into every digit from scratch.",
    (844, "slow"): "For each letter, look ahead to see if it gets erased.",
    (622, "slow"): "Copy the whole list for every change.",
    (389, "slow"): "Count each letter in both texts with a full scan.",
    (341, "slow"): "Walk from the start again for every call.",
    (860, "slow"): "Replay all earlier customers for each new one.",
    (647, "slow"): "Compare both ends of every substring.",
    (657, "slow"): "For every move, count it and its opposite again.",
    (1221, "slow"): "Count every prefix again from the start.",
    (443, "slow"): "Shift the rest of the list after every run.",
    (347, "slow"): "Count each distinct value with a full scan.",
    (606, "slow"): "Copy the pieces of both subtrees at every node.",
    (110, "fast"): "Send the height up, or -1 as soon as a side is unbalanced.",
}

FIXED = {
    445: (100, "The input is at most 100 digits."),
    1491: (100, "The input is at most 100 salaries."),
    144: (100, "The input is at most 100 nodes."),
    145: (100, "The input is at most 100 nodes."),
    2011: (100, "The input is at most 100 operations."),
    1732: (100, "The input is at most 100 numbers."),
    1290: (30, "The input is at most 30 nodes."),
    38: (30, "n is at most 30."),
    1431: (100, "The input is at most 100 numbers."),
    1544: (100, "The input is at most 100 characters."),
    1614: (100, "The input is at most 100 characters."),
    1768: (100, "The input is at most 100 characters per word."),
    3110: (100, "The input is at most 100 characters."),
    24: (100, "The input is at most 100 nodes."),
    929: (100, "The input is at most 100 addresses."),
    232: (99, "There are at most 100 calls."),
    225: (99, "There are at most 100 calls."),
    771: (50, "The input is at most 50 characters."),
    1051: (100, "The input is at most 100 students."),
    1046: (30, "The input is at most 30 stones."),
    78: (10, "The input is at most 10 numbers."),
    90: (10, "The input is at most 10 numbers."),
    47: (7, "The input is at most 8 numbers."),
    784: (12, "The input is at most 12 characters."),
    131: (13, "The input is at most 16 characters."),
    95: (7, "n is at most 8."),
    797: (12, "The input is at most 15 nodes."),
    832: (400, "The image is at most 20 by 20."),
    766: (400, "The matrix is at most 20 by 20."),
    509: (22, "n is at most 30."),
    59: (16, "n is at most 20."),
    2000: (250, "The input is at most 250 characters."),
    791: (200, "The input is at most 200 characters."),
    8: (200, "The input is at most 200 characters."),
    62: (9, "The answer must fit in 32 bits, which keeps both sides small."),
    1071: (1000, "Python joins and compares texts this short in almost no time."),
    241: (10, "The expression has at most 10 numbers."),
    65: (20, "The input is at most 20 characters."), 394: (30, "The input is at most 30 characters."),
    1108: (15, "An address has at most 15 characters."), 37: (81, "The board is always 9 by 9."),
    171: (300, "The input is at most 7 letters."), 60: (9, "n is at most 9."), 994: (100, "The grid has at most 100 cells."),
    216: (5, "There are only nine digits to pick from."), 93: (12, "An address has at most 12 digits."),
    301: (14, "The input is at most 25 characters."), 752: (500, "There are always 10,000 codes to search."),
    231: (2**31 - 1, SINGLE), 342: (2**30, SINGLE), 1342: (983039, SINGLE), 461: (2**30, SINGLE), 476: (2**31 - 2, SINGLE),
    7: (1463847412, SINGLE), 326: (3**19, SINGLE), 258: (2**31 - 1, SINGLE), 670: (98765432, SINGLE),
    1281: (99999, SINGLE), 263: (2**31 - 1, SINGLE), 273: (1999999999, SINGLE),
    40: (15, "The number of combinations does not follow a simple formula."),
    126: (200, "The number of shortest paths does not follow a simple formula."),
}
NO_FORMULA = {
   51: "The number of boards does not follow a simple formula."}

# (problem, solution): (time, space). None keeps the label from the source data.
LABEL = {
    # Some costs keep a fixed part, because it matters at these sizes: a loop over a fixed range,
    # or list.insert, which moves about 500 items in the time of one Python step.
    (863, "slow"): ("O(n * h)=n*log2(n)", None),
    (561, "fast"): ("O(n + range)=n+10000", "O(n)"),
    (733, "slow"): ("O(m * n * (m + n))=n**1.5", None),
    (1631, "slow"): ("O(m * n * (m + n))=n**1.5", None),
    (1091, "slow"): ("O(m * n * (m + n))=n**1.5", None),
    (409, "slow"): ("O(n * alphabet)=n", "O(alphabet)=1"),
    (1710, "fast"): ("O(n + 1000)=n+1000", "O(n + 1000)=n"),
    (729, "fast"): ("O(log n) per call=n*log2(n)", None),
    (981, "fast"): ("O(log n) per call=n*log2(n)", None),
    (429, "slow"): ("O(n * h)=n*(n/25+5)", None),
    (416, "fast"): ("O(n * sum)=n*(n+30)", "O(sum)=n"),
    (406, "fast"): ("O(n^2)=n*(n+500)", None),
    (938, "fast"): ("O(h + matches)=log2(n)", None),
    (1122, "slow"): ("O(n^2 * distinct)=n**3", None),
    (316, "slow"): ("O(n * alphabet)=n", None),
    (1268, "fast"): ("O(n log n + L log n)=n+500", "O(output)=1"),
    (410, "slow"): ("O(n^2 * k)=n**3", None),
    (347, "slow"): ("O(n * distinct)=n**1.5", "O(distinct)=n**.5"),
    (309, "slow"): ("O(1.75^n)=1.7549**n", "call stack"),
    (740, "slow"): ("O(1.62^distinct * n)=1.618**n*(n+12)", "O(n)=1"),
    (787, "slow"): ("O(2^n * E)=2**n*(n**2+30)", "O(n)"),
    (10, "slow"): ("O(n^stars)=comb(n+8,8)", "call stack"),
    (44, "slow"): ("O(n^stars)=comb(n+1,1)+comb(n+1,2)+comb(n+1,3)+comb(n+1,4)+comb(n+1,5)+comb(n+1,6)+comb(n+1,7)", "call stack"),
    (332, "slow"): ("O(n!)=factorial((n-3)//2)**2*(n+10)", "O(n)=1"),
    (763, "slow"): (None, "O(1)"),
    (1422, "slow"): (None, "O(1)"),
    (860, "slow"): (None, "O(1)"),
    (389, "slow"): (None, "O(1)"),
    (1221, "slow"): (None, "O(1)"),
    (647, "slow"): (None, "O(1)"),
    (443, "slow"): (None, "O(1)"),
    (657, "slow"): (None, "O(1)"),
    (341, "slow"): (None, "O(n)"),
    (844, "slow"): (None, "O(n)=1"),
    (1337, "slow"): (None, "O(k)=1"),  # k is at most 50 here, which is under the fixed cost.
    (1091, "fast"): (None, "O(side)=n**.5"),
    # A list takes 56 bytes before its first item. For many short lists that is n + 16 in the cost, not n.
    # The source called these O(1), but they copy the input or build new numbers for it.
    (1920, "fast"): (None, "O(n)"), (645, "fast"): (None, "O(n)"), (227, "fast"): (None, "O(n)"), (389, "fast"): (None, "O(n)"),
    (643, "fast"): (None, "O(k)=n"), (1423, "fast"): (None, "O(k)=n"), (1456, "fast"): (None, "O(k)=n"), (152, "fast"): (None, "O(n)"),
    (1930, "fast"): (None, "O(n)"), (953, "fast"): (None, "O(total characters)=n"),
    (1365, "fast"): (None, "O(n + 100)=n"), (1122, "fast"): (None, "O(n + 1000)=n"), 
    # New nodes, new values or an output list, on top of the stack.
    (109, "fast"): (None, "O(n)"), (109, "slow"): (None, "O(n)"), (1008, "fast"): (None, "O(n)"), (538, "fast"): (None, "O(n)"),
    (501, "fast"): (None, "O(n)"), (445, "slow"): (None, "O(n)"), (118, "fast"): (None, "O(n^2)"), (118, "slow"): (None, "O(n^2)"),
    (59, "fast"): (None, "O(n^2)"), (1161, "slow"): (None, "O(width)=n"),
    # The source overstated these.
    (853, "slow"): (None, "O(1)"), (1662, "slow"): (None, "O(1)"), (85, "slow"): (None, "O(1)"), (1448, "slow"): (None, "O(h^2)=log2(n)**2"),
    (771, "fast"): (None, "O(alphabet)=1"), (804, "slow"): (None, "O(L)=1"),
    # These depend on the output or on k, and the timing input keeps that small.
    (532, "slow"): (None, "O(pairs)=1"), (187, "slow"): (None, "O(output)=1"), (1903, "fast"): (None, "O(output)=1"),
    (113, "fast"): (None, "O(h + output)=log2(n)"), (974, "fast"): (None, "O(k)=1"),
    (992, "fast"): (None, "O(k)=1"), (992, "slow"): (None, "O(k)=1"), (18, "slow"): (None, "O(output)=1"),
    (559, "fast"): (None, "O(width)=1"), (1930, "slow"): (None, "O(output)=1"),
    # The timing tree is a chain, so its height is n.
    (437, "fast"): (None, "O(h)=n"), (572, "slow"): (None, "O(h)=n"),
    # The list of results of all calls is measured too.
    (1603, "fast"): (None, "O(1)=n"), (304, "fast"): (None, "O(m * n)=n"), (304, "slow"): (None, "O(1)=n"), (933, "fast"): (None, "O(3000)=n"),
    # The slow solution only runs on fewer than 20 items, where fixed costs hide this growth.
    (785, "slow"): ("O(2^V * E)=2**n", "O(V)=1"),
    (516, "slow"): ("O(2^n)=2**n", "O(n)=1"), (931, "slow"): ("O(3^n * n)=3**(n**.5)*n**.5", "O(n)=1"),
    (140, "slow"): ("O(n * 2^n)=n*2**n", "O(n)=1"), (312, "slow"): ("O(n!)=factorial(n)", "O(n^2)=n"),
    (983, "slow"): ("O(1.26^n)=1.256**n", "O(n)"), (1155, "slow"): ("O(k^n)=6**n", "O(n)"), (132, "slow"): ("O(n * 2^n)=2**n", "O(n)"),
    (96, "slow"): ("O(3^n)=3**n", "O(n)"), (329, "slow"): ("O(4^side)=comb(2*isqrt(n)+2,isqrt(n)+1)", "O(path)=n**.5"),
    (31, "slow"): ("O(n! * n)=factorial(n)", None), (38, "fast"): ("O(answer)=1.3036**n", "O(answer)=1.3036**n"),
    (38, "slow"): ("O(answer^2)=1.7**n", "O(answer)=1.3036**n"), (1423, "slow"): ("O(2^k)=2**n", None),
    (787, "fast"): ("O(k * E)=n**3", "O(n)"),
    (337, "slow"): ("O(n^1.7)=n**1.694", None), (377, "slow"): ("O(1.7^target)=1.7026**n", None),
    (377, "fast"): ("O(target * n)=n", None), (516, "fast"): (None, None),
    (51, "slow"): ("O(n! * n)=1", "O(output)=1"), (51, "fast"): ("O(n!)=1", "O(output)=1"),
    (78, "fast"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"), (78, "slow"): ("O(n^2 * 2^n)=n**2*2**n", "O(n * 2^n)=(n+16)*2**n"),
    (90, "fast"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"), (90, "slow"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"),
    (47, "fast"): ("O(n * n!)=n*factorial(n)", "O(n * n!)=n*factorial(n)"), (47, "slow"): ("O(n * n!)=n*factorial(n)", "O(n * n!)=n*factorial(n)"),
    (131, "fast"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"), (131, "slow"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"),
    (784, "fast"): ("O(n * 2^n)=2**n", "O(n * 2^n)=2**n"), (784, "slow"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=2**n"),
    (89, "fast"): ("O(2^n)=2**n", "O(2^n)=2**n"), (89, "slow"): ("O(4^n)=4**n", "O(2^n)=2**n"),
    (797, "fast"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"), (797, "slow"): ("O(n * 2^n)=n*2**n", "O(n * 2^n)=(n+16)*2**n"),
    (10, "fast"): ("O(m * n)=n", "O(n)=1"),
    (44, "fast"): ("O(m * n)=n**2", None),
    (115, "slow"): ("O(2^m)=2**n", "call stack"), 
    (241, "fast"): ("O(answers)=comb(2*n-2,n-1)/n", "O(answers)=comb(2*n-2,n-1)/n"),
    (241, "slow"): ("O(n * answers)=comb(2*n-2,n-1)/n", "O(answers)=comb(2*n-2,n-1)/n"),
    (1155, "fast"): ("O(n * target)=n**2", None),
    (368, "slow"): ("O(2^n)=2**n", None), 
    (1143, "slow"): ("O(2^(m + n))=comb(2*n,n)", "call stack"), (583, "slow"): ("O(2^(m + n))=comb(2*n,n)", "call stack"),
    (62, "slow"): ("O(2^(m + n))=comb(2*n,n)", "call stack"), 
    (678, "slow"): ("O(3^stars)=3**(n/2)", "call stack"), 
    (140, "fast"): ("O(n + output)=n", "O(n + output)=n"), (95, "fast"): ("O(answers)=comb(2*n,n)/(n+1)", "O(answers)=comb(2*n,n)/(n+1)"),
    (95, "slow"): ("O(n * n!)=n*factorial(n)", "O(n * answers)=n*comb(2*n,n)/(n+1)"),
    (518, "slow"): ("O(amount^coins)=(n+21)**5", "call stack"), (518, "fast"): ("O(amount * coins)=n", None),
    (119, "slow"): ("O(2^n)=2**n", None), (509, "slow"): ("O(1.62^n)=1.618**n", "call stack"),
    (746, "slow"): ("O(1.62^n)=1.618**n", "call stack"), (91, "slow"): ("O(1.62^n)=1.618**n", "call stack"),
    (213, "slow"): ("O(1.62^n)=1.618**n", None), (1137, "slow"): ("O(1.84^n)=1.8393**n", "call stack"),
    (343, "slow"): ("O(2^n)=2**n", None), (416, "slow"): ("O(2^n)=2**n", "call stack"), 
    (494, "slow"): ("O(2^n)=2**n", "call stack"), (494, "fast"): ("O(n * sum)=n**2", None), 
    (264, "slow"): ("O(answer)=2.71828**((7.353*n)**(1/3))", None),
    (743, "fast"): ("O(E log V)=n**2", "O(V + E)=n**2"), (743, "slow"): ("O(V * E)=n**3", None),
    (40, "fast"): ("O(2^n)=1", "O(output)=1"), (40, "slow"): ("O(n * 2^n)=1", "O(output)=1"),
    (126, "fast"): ("O(n * L^2 + output)=1", "O(n * L)=1"), (126, "slow"): ("O(paths * n * L)=1", "O(paths * L)=1"),
    (301, "fast"): ("O(2^n)=1", "O(output)=1"), (301, "slow"): ("O(n * 2^n)=1", "O(output)=1"),
    (37, "fast"): ("O(9^empty)=1", "O(81)=1"), (37, "slow"): ("O(9^empty)=1", "O(81)=1"),
    (216, "fast"): ("O(C(9, k))=1", "O(output)=1"), (216, "slow"): ("O(9^k)=1", "O(output)=1"),
    (752, "slow"): ("O(codes * dead ends)=1", "O(codes)=1"), (752, "fast"): ("O(codes)=1", "O(codes)=1"),
    (437, "slow"): ("O(n * h)=n**2", None), (144, "slow"): ("O(n * h)=n**2", None), (145, "slow"): ("O(n * h)=n**2", None),
    (606, "slow"): ("O(n * h)=n**2", None), (1011, "slow"): ("O(n * sum)=n", None), (875, "slow"): ("O(n * max pile)=n", None),
    (1283, "slow"): ("O(n * max)=n", None), (1295, "slow"): ("O(n * max)=n", None), (1482, "slow"): ("O(n * days)=n**2", None),
}

CUSTOM = {
    "as_close": """def as_close(args, got, want):
    return abs(got - args[1]) == abs(want - args[1])""",
    "by_parity": """def by_parity(args, got, want):
    odd = [x % 2 for x in got]
    return odd == sorted(odd) and sorted(got) == sorted(args[0])""",
    "same_groups": """def same_groups(args, got, want):
    return [sorted(x) for x in got] == [sorted(x) for x in want]""",
    "in_order": """def in_order(args, got, want):
    order, s = args
    place = [order.index(c) for c in got if c in order]
    return place == sorted(place) and sorted(got) == sorted(s)""",
    "fewest_removed": """def fewest_removed(args, got, want):
    letters, depth = iter(args[0]), 0
    for c in got:
        depth += (c == '(') - (c == ')')
        if depth < 0 or c not in letters:
            return False
    return depth == 0 and len(got) == len(want)""",
    "bst_with": """def bst_with(args, got, want):
    seen = walk(got, 'in') if got else []
    return seen == sorted([x for x in args[0] if x is not None] + [args[1]])""",
    "bst_without": """def bst_without(args, got, want):
    seen = walk(got, 'in') if got else []
    return seen == sorted(x for x in args[0] if x is not None and x != args[1])""",
    "solved_board": """def solved_board(args, got, want):
    digits = sorted('123456789')
    boxes = [[got[r + i][c + j] for i in range(3) for j in range(3)] for r in (0, 3, 6) for c in (0, 3, 6)]
    kept = all(a in ('.', b) for old, new in zip(args[0], got) for a, b in zip(old, new))
    return kept and all(sorted(line) == digits for line in [*got, *zip(*got), *boxes])""",
    "gray_code": """def gray_code(args, got, want):
    size = 2 ** args[0]
    return (got[0] == 0 and sorted(got) == list(range(size))
            and all((got[i - 1] ^ got[i]).bit_count() == 1 for i in range(size)))""",
    "divisible_subset": """def divisible_subset(args, got, want):
    a = sorted(got)
    return len(a) == len(want) and set(a) <= set(args[0]) and all(y % x == 0 and x != y for x, y in zip(a, a[1:]))""",
    "top_counts": """def top_counts(args, got, want):
    count = Counter(args[0])
    return len(set(got)) == len(want) and sorted(count[x] for x in got) == sorted(count[x] for x in want)""",
    "nearest": """def nearest(args, got, want):
    far = lambda points: sorted(x * x + y * y for x, y in points)
    return far(got) == far(want) and not Counter(map(tuple, got)) - Counter(map(tuple, args[0]))""",
    "reorganized": """def reorganized(args, got, want):
    if not want:
        return not got
    return sorted(got) == sorted(args[0]) and all(a != b for a, b in zip(got, got[1:]))""",
    "by_frequency": """def by_frequency(args, got, want):
    count = Counter(args[0])
    blocks = [c for i, c in enumerate(got) if i == 0 or got[i - 1] != c]
    sizes = [count[c] for c in blocks]
    return Counter(got) == count and len(blocks) == len(count) and sizes == sorted(sizes, reverse=True)""",
}

# Stored inputs the slower solution cannot finish, or that a checker cannot read.
SKIP_KNOWN = {1155: [[30, 30, 500]], 109: [[[]]]}
