class Solution:
    def numDecodings(self, s):
        a, b = 0, 1
        for i, ch in enumerate(s):
            c = b if ch != '0' else 0
            if i and '10' <= s[i - 1:i + 1] <= '26':
                c += a
            a, b = b, c
        return b
