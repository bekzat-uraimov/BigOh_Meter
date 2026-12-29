class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)
        if grid[0][0] or grid[-1][-1]:
            return -1
        grid[0][0], level, d = 1, [(0, 0)], 1
        while level:
            nxt = []
            for i, j in level:
                if i == j == n - 1:
                    return d
                for x in range(max(0, i - 1), min(n, i + 2)):
                    for y in range(max(0, j - 1), min(n, j + 2)):
                        if not grid[x][y]:
                            grid[x][y] = 1
                            nxt.append((x, y))
            level, d = nxt, d + 1
        return -1
