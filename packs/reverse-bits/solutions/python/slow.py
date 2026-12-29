class Solution:
    def reverseBits(self, n):
        s = ''
        for _ in range(32):
            s = s + str(n % 2)
            n //= 2
        return int(s, 2)
