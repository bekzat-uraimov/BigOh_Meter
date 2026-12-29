class Solution:
    def addStrings(self, num1, num2):
        n = max(len(num1), len(num2))
        a, b = num1.zfill(n), num2.zfill(n)
        out = []
        for i in range(-1, n):
            carry = 0
            for j in range(n - 1, i, -1):
                carry = int(a[j]) + int(b[j]) + carry > 9
            here = int(a[i]) + int(b[i]) if i >= 0 else 0
            out.append(str((here + carry) % 10))
        return ''.join(out).lstrip('0') or '0'
