class Solution:
    def hammingDistance(self, x, y):
        x, c = x ^ y, 0
        while x:
            x &= x - 1
            c += 1
        return c
