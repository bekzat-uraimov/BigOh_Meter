class Solution:
    def lengthOfLongestSubstring(self, s):
        best = 0
        for i in range(len(s)):
            j = i
            while j < len(s) and s[j] not in s[i:j]:
                j += 1
            best = max(best, j - i)
        return best
