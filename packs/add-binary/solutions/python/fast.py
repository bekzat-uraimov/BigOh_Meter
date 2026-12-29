class Solution:
    def addBinary(self, a, b):
        i, j, carry, out = len(a) - 1, len(b) - 1, 0, []
        while i >= 0 or j >= 0 or carry:
            if i >= 0:
                carry += a[i] == '1'
                i -= 1
            if j >= 0:
                carry += b[j] == '1'
                j -= 1
            out.append('1' if carry & 1 else '0')
            carry >>= 1
        return ''.join(reversed(out))
