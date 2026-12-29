class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid):
        dp = [1] + [0] * (len(obstacleGrid[0]) - 1)
        for row in obstacleGrid:
            for j, x in enumerate(row):
                if x:
                    dp[j] = 0
                elif j:
                    dp[j] += dp[j - 1]
        return dp[-1]
