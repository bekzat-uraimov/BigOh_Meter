class Solution:
    def longestPalindromeSubseq(self, s):
        n = len(s)
        dp = [0] * n
        for i in range(n - 1, -1, -1):
            diag, dp[i] = 0, 1
            for j in range(i + 1, n):
                cur = diag + 2 if s[i] == s[j] else max(dp[j], dp[j - 1])
                diag, dp[j] = dp[j], cur
        return dp[-1]
