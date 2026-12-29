class Solution:
    def myPow(self, x, n):
        if n < 0:
            x, n = 1 / x, -n
        out = 1.0
        while n:
            if n & 1:
                out *= x
            x *= x
            n >>= 1
        return out
