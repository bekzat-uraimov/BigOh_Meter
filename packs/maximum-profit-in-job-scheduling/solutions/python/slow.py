class Solution:
    def jobScheduling(self, startTime, endTime, profit):
        jobs = sorted(zip(endTime, startTime, profit))
        dp = [0] * len(jobs)
        for i, (e, s, p) in enumerate(jobs):
            dp[i] = p
            for j in range(i):
                if jobs[j][0] <= s:
                    dp[i] = max(dp[i], dp[j] + p)
        return max(dp)
