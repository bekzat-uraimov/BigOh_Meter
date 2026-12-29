class Solution:
    def solveNQueens(self, n):
        out, cols, full = [], [], (1 << n) - 1
        def go(c, d1, d2):
            if c == full:
                out.append(['.' * k + 'Q' + '.' * (n - k - 1) for k in cols])
                return
            free = full & ~(c | d1 | d2)
            while free:
                bit = free & -free
                free ^= bit
                cols.append(bit.bit_length() - 1)
                go(c | bit, (d1 | bit) << 1, (d2 | bit) >> 1)
                cols.pop()
        go(0, 0, 0)
        return out
