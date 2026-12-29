class Solution:
    def isHappy(self, n):
        for _ in range(1000):
            n = sum(int(d) ** 2 for d in str(n))
        return n == 1
