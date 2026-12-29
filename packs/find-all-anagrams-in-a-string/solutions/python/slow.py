class Solution:
    def findAnagrams(self, s, p):
        key, k = sorted(p), len(p)
        return [i for i in range(len(s) - k + 1) if sorted(s[i:i + k]) == key]
