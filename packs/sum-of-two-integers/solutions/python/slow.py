class Solution:
    def getSum(self, a, b):
        mask = 0xffffffff
        def step(x, up):
            bit = 1
            while bit < 2**32 and bool(x & bit) == up:
                x ^= bit
                bit <<= 1
            return (x ^ bit) & mask
        x, up = a & mask, b > 0
        for _ in range(abs(b)):
            x = step(x, up)
        return x if x < 2**31 else x - 2**32
