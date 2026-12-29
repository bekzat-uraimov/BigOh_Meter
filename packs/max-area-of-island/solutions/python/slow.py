class Solution:
    def maxAreaOfIsland(self, grid):
        m, n = len(grid), len(grid[0])
        def area(i, j):
            seen, st = {(i, j)}, [(i, j)]
            while st:
                a, b = st.pop()
                for c in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= c[0] < m and 0 <= c[1] < n and grid[c[0]][c[1]] and c not in seen:
                        seen.add(c)
                        st.append(c)
            return len(seen)
        return max((area(i, j) for i in range(m) for j in range(n) if grid[i][j]), default=0)
