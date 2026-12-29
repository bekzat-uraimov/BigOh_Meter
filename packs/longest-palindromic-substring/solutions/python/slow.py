class Solution:
    def longestPalindrome(self, s):
        best = ''
        for i in range(len(s)):
            for j in range(i, len(s)):
                l, r = i, j
                while l < r and s[l] == s[r]:
                    l += 1
                    r -= 1
                if l >= r and j - i + 1 > len(best):
                    best = s[i:j + 1]
        return best
