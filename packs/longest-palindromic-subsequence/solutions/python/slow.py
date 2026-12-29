class Solution:
    def longestPalindromeSubseq(self, s):
        def go(i, j):
            if i >= j:
                return int(i == j)
            if s[i] == s[j]:
                return 2 + go(i + 1, j - 1)
            return max(go(i + 1, j), go(i, j - 1))
        return go(0, len(s) - 1)
