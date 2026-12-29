class Solution:
    def countNegatives(self, grid):
        n, j, c = len(grid[0]), 0, 0
        for row in reversed(grid):
            while j < n and row[j] >= 0:
                j += 1
            c += n - j
        return c
