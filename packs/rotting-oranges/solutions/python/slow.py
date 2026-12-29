class Solution:
    def orangesRotting(self, grid):
        m, n, t = len(grid), len(grid[0]), 0
        while True:
            new = [row[:] for row in grid]
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 1 and any(0 <= x < m and 0 <= y < n and grid[x][y] == 2
                                               for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))):
                        new[i][j] = 2
            if new == grid:
                return -1 if any(1 in row for row in grid) else t
            grid, t = new, t + 1
