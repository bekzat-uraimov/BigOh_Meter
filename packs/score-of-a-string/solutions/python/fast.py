class Solution:
    def scoreOfString(self, s):
        total, prev = 0, ord(s[0])
        for ch in s:
            x = ord(ch)
            total += abs(x - prev)
            prev = x
        return total
