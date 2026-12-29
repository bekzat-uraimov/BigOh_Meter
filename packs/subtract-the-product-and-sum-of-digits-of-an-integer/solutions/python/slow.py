class Solution:
    def subtractProductAndSum(self, n):
        p, s, a, b = 1, 0, str(n), str(n)
        while a:
            p, a = p * int(a[0]), a[1:]
        while b:
            s, b = s + int(b[0]), b[1:]
        return p - s
