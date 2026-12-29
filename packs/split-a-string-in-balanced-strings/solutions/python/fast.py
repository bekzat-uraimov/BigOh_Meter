class Solution:
    def balancedStringSplit(self, s):
        d = c = 0
        for ch in s:
            d += 1 if ch == 'L' else -1
            if d == 0:
                c += 1
        return c
