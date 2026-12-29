class Solution:
    def hammingDistance(self, x, y):
        a, b = bin(x)[2:].zfill(32), bin(y)[2:].zfill(32)
        c = 0
        for i in range(32):
            if a[i] != b[i]:
                c += 1
        return c
