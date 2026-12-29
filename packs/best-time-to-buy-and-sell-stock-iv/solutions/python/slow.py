class Solution:
    def maxProfit(self, k, prices):
        n = len(prices)
        dp = [[0] * n for _ in range(k + 1)]
        for t in range(1, k + 1):
            for i in range(1, n):
                dp[t][i] = dp[t][i - 1]
                for j in range(i):
                    dp[t][i] = max(dp[t][i], prices[i] - prices[j] + (dp[t - 1][j - 1] if j else 0))
        return dp[k][-1]
