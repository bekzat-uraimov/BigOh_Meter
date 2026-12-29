class Solution:
    def maxAreaOfIsland(self, grid):
        m, n, best = len(grid), len(grid[0]), 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    grid[i][j], st, area = 0, [(i, j)], 0
                    while st:
                        a, b = st.pop()
                        area += 1
                        for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                            if 0 <= x < m and 0 <= y < n and grid[x][y]:
                                grid[x][y] = 0
                                st.append((x, y))
                    best = max(best, area)
        return best
