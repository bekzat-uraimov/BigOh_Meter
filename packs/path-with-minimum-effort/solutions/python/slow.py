class Solution:
    def minimumEffortPath(self, heights):
        m, n = len(heights), len(heights[0])
        best = [[float('inf')] * n for _ in range(m)]
        best[-1][-1], changed = 0, True
        while changed:
            changed = False
            for i in range(m):
                for j in range(n):
                    for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                        if 0 <= x < m and 0 <= y < n:
                            e = max(best[x][y], abs(heights[x][y] - heights[i][j]))
                            if e < best[i][j]:
                                best[i][j], changed = e, True
        return best[0][0]
