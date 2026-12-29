class Solution:
    def longestCommonSubsequence(self, text1, text2):
        dp = [0] * (len(text2) + 1)
        for a in text1:
            diag = 0
            for j, b in enumerate(text2, 1):
                cur = diag + 1 if a == b else max(dp[j], dp[j - 1])
                diag, dp[j] = dp[j], cur
        return dp[-1]
