class Solution:
    def numSquares(self, n):
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = min(dp[i - j * j] for j in range(1, math.isqrt(i) + 1)) + 1
        return dp[n]
