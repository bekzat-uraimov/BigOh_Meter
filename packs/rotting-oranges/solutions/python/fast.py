class Solution:
    def orangesRotting(self, grid):
        m, n = len(grid), len(grid[0])
        level = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 2]
        fresh, t = sum(row.count(1) for row in grid), 0
        while level and fresh:
            t, nxt = t + 1, []
            for i, j in level:
                for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                        grid[x][y] = 2
                        fresh -= 1
                        nxt.append((x, y))
            level = nxt
        return -1 if fresh else t
