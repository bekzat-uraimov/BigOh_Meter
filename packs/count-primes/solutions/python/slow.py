class Solution:
    def countPrimes(self, n):
        c = 0
        for x in range(2, n):
            d = 2
            while d * d <= x and x % d:
                d += 1
            c += d * d > x
        return c
