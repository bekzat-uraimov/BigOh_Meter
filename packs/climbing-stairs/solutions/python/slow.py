class Solution:
    def climbStairs(self, n):
        if n < 2:
            return 1
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)
