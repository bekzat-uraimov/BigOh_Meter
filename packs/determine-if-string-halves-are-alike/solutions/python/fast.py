class Solution:
    def halvesAreAlike(self, s):
        v, h, d = set('aeiouAEIOU'), len(s) // 2, 0
        for i in range(h):
            d += (s[i] in v) - (s[i + h] in v)
        return d == 0
