class Solution:
    def numDecodings(self, s):
        def go(i):
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0
            return go(i + 1) + (go(i + 2) if i + 1 < len(s) and s[i:i + 2] <= '26' else 0)
        return go(0)
