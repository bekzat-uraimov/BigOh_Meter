class Solution:
    def arrangeCoins(self, n):
        return (math.isqrt(8 * n + 1) - 1) // 2
