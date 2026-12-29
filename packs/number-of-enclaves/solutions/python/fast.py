class Solution:
    def numEnclaves(self, grid):
        m, n = len(grid), len(grid[0])
        st = [(i, j) for i in range(m) for j in range(n) if i in (0, m - 1) or j in (0, n - 1)]
        while st:
            i, j = st.pop()
            if 0 <= i < m and 0 <= j < n and grid[i][j]:
                grid[i][j] = 0
                st += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
        return sum(map(sum, grid))
