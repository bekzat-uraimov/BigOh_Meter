class Solution:
    def splitArray(self, nums, k):
        p, n = [0] + list(itertools.accumulate(nums)), len(nums)
        dp = [0] + [float('inf')] * n
        for _ in range(k):
            dp = [float('inf')] + [min(max(dp[j], p[i] - p[j]) for j in range(i)) for i in range(1, n + 1)]
        return dp[n]
