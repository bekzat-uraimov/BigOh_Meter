class Solution:
    def coinChange(self, coins, amount):
        dp = [0] + [amount + 1] * amount
        for c in coins:
            for a in range(c, amount + 1):
                if dp[a - c] + 1 < dp[a]:
                    dp[a] = dp[a - c] + 1
        return dp[amount] if dp[amount] <= amount else -1
