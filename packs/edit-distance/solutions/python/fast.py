class Solution:
    def minDistance(self, word1, word2):
        dp = list(range(len(word2) + 1))
        for i, a in enumerate(word1, 1):
            diag, dp[0] = dp[0], i
            for j, b in enumerate(word2, 1):
                cur = diag if a == b else 1 + min(diag, dp[j], dp[j - 1])
                diag, dp[j] = dp[j], cur
        return dp[-1]
