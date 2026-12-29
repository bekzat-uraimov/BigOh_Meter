class Solution:
    def hammingWeight(self, n):
        c = 0
        for i in range(32):
            if n // 2 ** i % 2 == 1:
                c += 1
        return c
