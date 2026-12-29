class Solution:
    def isPowerOfThree(self, n):
        x = 1
        while x < n:
            x *= 3
        return x == n
