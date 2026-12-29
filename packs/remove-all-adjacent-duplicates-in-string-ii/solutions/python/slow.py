class Solution:
    def removeDuplicates(self, s, k):
        while True:
            for i in range(len(s) - k + 1):
                if s[i:i + k] == s[i] * k:
                    s = s[:i] + s[i + k:]
                    break
            else:
                return s
