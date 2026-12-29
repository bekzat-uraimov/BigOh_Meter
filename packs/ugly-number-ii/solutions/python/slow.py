class Solution:
    def nthUglyNumber(self, n):
        x = 0
        while n:
            x += 1
            y = x
            for p in (2, 3, 5):
                while y % p == 0:
                    y //= p
            n -= y == 1
        return x
