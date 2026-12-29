class Solution:
    def pacificAtlantic(self, heights):
        m, n, out = len(heights), len(heights[0]), []
        for i in range(m):
            for j in range(n):
                seen, st = {(i, j)}, [(i, j)]
                while st:
                    a, b = st.pop()
                    for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= x < m and 0 <= y < n and (x, y) not in seen and heights[x][y] <= heights[a][b]:
                            seen.add((x, y))
                            st.append((x, y))
                if any(x == 0 or y == 0 for x, y in seen) and any(x == m - 1 or y == n - 1 for x, y in seen):
                    out.append([i, j])
        return out
