class Solution:
    def isPowerOfFour(self, n):
        x = 1
        while x < n:
            x *= 4
        return x == n
