class Solution:
    def longestCommonPrefix(self, strs):
        best = ''
        for k in range(1, len(strs[0]) + 1):
            p = strs[0][:k]
            if all(len(s) >= k and all(s[i] == p[i] for i in range(k)) for s in strs):
                best = p
        return best
