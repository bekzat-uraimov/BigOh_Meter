class Solution:
    def removeStars(self, s):
        while '*' in s:
            i = s.index('*')
            s = s[:i - 1] + s[i + 1:]
        return s
