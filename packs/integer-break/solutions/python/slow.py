class Solution:
    def integerBreak(self, n):
        return max((max(i * (n - i), i * self.integerBreak(n - i)) for i in range(1, n)), default=1)
