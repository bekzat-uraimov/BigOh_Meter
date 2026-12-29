class Solution:
    def makeGood(self, s):
        while True:
            for i in range(len(s) - 1):
                if s[i] != s[i + 1] and s[i].lower() == s[i + 1].lower():
                    s = s[:i] + s[i + 2:]
                    break
            else:
                return s
