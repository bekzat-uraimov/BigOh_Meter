class Solution:
    def countPalindromicSubsequence(self, s):
        out = set()
        for i in range(1, len(s) - 1):
            for a in s[:i]:
                if a in s[i + 1:]:
                    out.add((a, s[i]))
        return len(out)
