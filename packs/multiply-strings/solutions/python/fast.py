class Solution:
    def multiply(self, num1, num2):
        a, b = [int(c) for c in reversed(num1)], [int(c) for c in reversed(num2)]
        out = [0] * (len(a) + len(b))
        for i, x in enumerate(a):
            carry = 0
            for j, y in enumerate(b):
                carry, out[i + j] = divmod(out[i + j] + x * y + carry, 10)
            out[i + len(b)] = carry
        return ''.join(map(str, reversed(out))).lstrip('0') or '0'
