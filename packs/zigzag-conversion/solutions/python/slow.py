class Solution:
    def convert(self, s, numRows):
        if numRows == 1:
            return s
        grid = [[''] * len(s) for _ in range(numRows)]
        r = c = 0
        down = True
        for ch in s:
            grid[r][c] = ch
            if down and r == numRows - 1:
                down = False
            elif not down and r == 0:
                down = True
            if down:
                r += 1
            else:
                r -= 1
                c += 1
        return ''.join(ch for row in grid for ch in row if ch)
