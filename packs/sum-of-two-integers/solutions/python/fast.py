class Solution:
    def getSum(self, a, b):
        mask = 0xffffffff
        a, b = a & mask, b & mask
        while b:
            a, b = a ^ b, (a & b) << 1 & mask
        return a if a < 2**31 else a - 2**32
