class Solution:
    def numEnclaves(self, grid):
        m, n, c = len(grid), len(grid[0]), 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    seen, st, out = {(i, j)}, [(i, j)], False
                    while st:
                        a, b = st.pop()
                        for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                            if not (0 <= x < m and 0 <= y < n):
                                out = True
                            elif grid[x][y] and (x, y) not in seen:
                                seen.add((x, y))
                                st.append((x, y))
                    c += not out
        return c
