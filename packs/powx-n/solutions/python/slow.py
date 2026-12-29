class Solution:
    def myPow(self, x, n):
        if n < 0:
            x, n = 1 / x, -n
        out = 1.0
        for _ in range(n):
            out *= x
        return out
