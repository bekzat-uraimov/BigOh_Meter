class Solution:
    def reverseString(self, s):
        for i in range(len(s)):
            last = s[-1]
            for j in range(len(s) - 1, i, -1):
                s[j] = s[j - 1]
            s[i] = last
