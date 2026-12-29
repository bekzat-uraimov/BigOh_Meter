class Solution:
    def canWinNim(self, n):
        a = b = c = True
        for _ in range(n - 3):
            a, b, c = b, c, not (a and b and c)
        return c
