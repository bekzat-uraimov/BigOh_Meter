class Solution:
    def minPathSum(self, grid):
        dp = [0] + [float('inf')] * (len(grid[0]) - 1)
        for row in grid:
            dp[0] += row[0]
            for j in range(1, len(row)):
                dp[j] = min(dp[j], dp[j - 1]) + row[j]
        return dp[-1]
