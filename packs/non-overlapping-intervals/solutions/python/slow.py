class Solution:
    def eraseOverlapIntervals(self, intervals):
        a = sorted(intervals)
        dp = [1] * len(a)
        for i in range(len(a)):
            for j in range(i):
                if a[j][1] <= a[i][0] and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
        return len(a) - max(dp)
