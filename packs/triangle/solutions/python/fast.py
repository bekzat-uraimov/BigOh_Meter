class Solution:
    def minimumTotal(self, triangle):
        dp = triangle[-1][:]
        for row in reversed(triangle[:-1]):
            for j, x in enumerate(row):
                dp[j] = x + min(dp[j], dp[j + 1])
        return dp[0]
