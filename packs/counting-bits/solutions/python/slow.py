class Solution:
    def countBits(self, n):
        out = []
        for i in range(n + 1):
            c = 0
            while i:
                c += i % 2
                i //= 2
            out.append(c)
        return out
