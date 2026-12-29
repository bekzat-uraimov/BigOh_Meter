class Solution:
    def numRollsToTarget(self, n, k, target):
        mod, dp = 10**9 + 7, [1] + [0] * target
        for _ in range(n):
            new, s = [0] * (target + 1), 0
            for t in range(1, target + 1):
                s += dp[t - 1]
                if t > k:
                    s -= dp[t - k - 1]
                new[t] = s % mod
            dp = new
        return dp[target]
