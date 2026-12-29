class Solution:
    def multiply(self, num1, num2):
        def add(a, b):
            res, carry = '', 0
            n = max(len(a), len(b))
            a, b = a.rjust(n, '0'), b.rjust(n, '0')
            for i in range(n - 1, -1, -1):
                s = int(a[i]) + int(b[i]) + carry
                res = str(s % 10) + res
                carry = s // 10
            return '1' + res if carry else res
        total = '0'
        for d in num2:
            total = total + '0'
            for _ in range(int(d)):
                total = add(total, num1)
        return total.lstrip('0') or '0'
