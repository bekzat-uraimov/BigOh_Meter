class Solution:
    def trailingZeroes(self, n):
        f = 1
        for i in range(2, n + 1):
            f *= i
        c = 0
        while f % 10 == 0:
            f //= 10
            c += 1
        return c
