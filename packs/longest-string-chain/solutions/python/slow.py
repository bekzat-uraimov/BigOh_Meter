class Solution:
    def longestStrChain(self, words):
        words = sorted(words, key=len)
        def before(a, b):
            if len(a) + 1 != len(b):
                return False
            i = 0
            for ch in b:
                if i < len(a) and a[i] == ch:
                    i += 1
            return i == len(a)
        dp = [1] * len(words)
        for i in range(len(words)):
            for j in range(i):
                if before(words[j], words[i]):
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
