class Solution:
    def addBinary(self, a, b):
        n = max(len(a), len(b))
        a, b = a.zfill(n), b.zfill(n)

        def carry_into(i):
            carry = 0
            for j in range(n - 1, i, -1):
                carry = (a[j] == '1') + (b[j] == '1') + carry > 1
            return carry

        out = ['1'] if carry_into(-1) else []
        for i in range(n):
            out.append(str(((a[i] == '1') + (b[i] == '1') + carry_into(i)) % 2))
        return ''.join(out)
