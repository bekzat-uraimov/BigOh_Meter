class Solution:
    def findTargetSumWays(self, nums, target):
        s = sum(nums) + target
        if s < 0 or s % 2:
            return 0
        s //= 2
        dp = [1] + [0] * s
        for x in nums:
            for j in range(s, x - 1, -1):
                dp[j] += dp[j - x]
        return dp[s]
