class Solution:
    def countPalindromicSubsequence(self, s):
        return sum(len(set(s[s.find(ch) + 1:s.rfind(ch)])) for ch in set(s))
