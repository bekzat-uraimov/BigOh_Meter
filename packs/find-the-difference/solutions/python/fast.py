class Solution:
    def findTheDifference(self, s, t):
        x = 0
        for ch in s + t:
            x ^= ord(ch)
        return chr(x)
