class Solution:
    def minDistance(self, word1, word2):
        dp = [0] * (len(word2) + 1)
        for a in word1:
            diag = 0
            for j, b in enumerate(word2, 1):
                cur = diag + 1 if a == b else max(dp[j], dp[j - 1])
                diag, dp[j] = dp[j], cur
        return len(word1) + len(word2) - 2 * dp[-1]
