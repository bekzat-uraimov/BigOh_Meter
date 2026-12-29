class Solution:
    def jump(self, nums):
        n = len(nums)
        dp = [0] + [float('inf')] * (n - 1)
        for i in range(n):
            for j in range(i + 1, min(n, i + nums[i] + 1)):
                dp[j] = min(dp[j], dp[i] + 1)
        return dp[-1]
