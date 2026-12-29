class Solution:
    def minCut(self, s):
        if s == s[::-1]:
            return 0
        return 1 + min(self.minCut(s[k:]) for k in range(1, len(s)) if s[:k] == s[:k][::-1])
