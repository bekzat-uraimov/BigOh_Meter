class Solution:
    def arrangeCoins(self, n):
        k = 0
        while n > k:
            k += 1
            n -= k
        return k
