class Solution:
    def maxCoins(self, nums):
        a = [1] + nums + [1]
        n = len(a)
        dp = [[0] * n for _ in range(n)]
        for i in range(n - 3, -1, -1):
            for j in range(i + 2, n):
                w, row = a[i] * a[j], dp[i]
                row[j] = max(row[k] + w * a[k] + dp[k][j] for k in range(i + 1, j))
        return dp[0][-1]
