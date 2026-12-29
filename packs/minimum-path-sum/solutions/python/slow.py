class Solution:
    def minPathSum(self, grid):
        m, n = len(grid), len(grid[0])
        def go(i, j):
            if i == m or j == n:
                return float('inf')
            if i == m - 1 and j == n - 1:
                return grid[i][j]
            return grid[i][j] + min(go(i + 1, j), go(i, j + 1))
        return go(0, 0)
