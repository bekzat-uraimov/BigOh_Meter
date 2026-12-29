class Solution:
    def minimumEffortPath(self, heights):
        m, n = len(heights), len(heights[0])
        best, h = [[float('inf')] * n for _ in range(m)], [(0, 0, 0)]
        best[0][0] = 0
        while h:
            d, i, j = heapq.heappop(h)
            if i == m - 1 and j == n - 1:
                return d
            if d > best[i][j]:
                continue
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n:
                    e = max(d, abs(heights[x][y] - heights[i][j]))
                    if e < best[x][y]:
                        best[x][y] = e
                        heapq.heappush(h, (e, x, y))
