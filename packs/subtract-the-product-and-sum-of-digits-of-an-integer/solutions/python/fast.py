class Solution:
    def subtractProductAndSum(self, n):
        p, s = 1, 0
        while n:
            n, d = divmod(n, 10)
            p *= d
            s += d
        return p - s
