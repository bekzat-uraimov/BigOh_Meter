class Solution:
    def romanToInt(self, s):
        v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = prev = 0
        for ch in reversed(s):
            x = v[ch]
            total += x if x >= prev else -x
            prev = x
        return total
