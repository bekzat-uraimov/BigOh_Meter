class Solution:
    def addStrings(self, num1, num2):
        i, j, carry, out = len(num1) - 1, len(num2) - 1, 0, []
        while i >= 0 or j >= 0 or carry:
            if i >= 0:
                carry += ord(num1[i]) - 48
                i -= 1
            if j >= 0:
                carry += ord(num2[j]) - 48
                j -= 1
            out.append(chr(carry % 10 + 48))
            carry //= 10
        return ''.join(reversed(out))
