class Solution:
    def findComplement(self, num):
        s, bits = '', ''
        while num:
            bits = str(num % 2) + bits
            num //= 2
        for b in bits:
            s = s + ('0' if b == '1' else '1')
        return int(s, 2)
