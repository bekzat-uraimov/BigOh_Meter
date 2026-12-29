class Solution:
    def totalNQueens(self, n):
        full = (1 << n) - 1
        def go(cols, d1, d2):
            if cols == full:
                return 1
            total, free = 0, full & ~(cols | d1 | d2)
            while free:
                bit = free & -free
                free ^= bit
                total += go(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1)
            return total
        return go(0, 0, 0)
