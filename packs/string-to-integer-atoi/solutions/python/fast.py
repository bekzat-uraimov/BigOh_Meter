class Solution:
    def myAtoi(self, s):
        i, n = 0, len(s)
        while i < n and s[i] == ' ':
            i += 1
        sign = 1
        if i < n and s[i] in '+-':
            sign = -1 if s[i] == '-' else 1
            i += 1
        x = 0
        while i < n and '0' <= s[i] <= '9':
            x = x * 10 + int(s[i])
            i += 1
        return max(-2**31, min(2**31 - 1, sign * x))
