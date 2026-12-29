class Solution:
    def numJewelsInStones(self, jewels, stones):
        c = 0
        for s in stones:
            for j in jewels:
                if s == j:
                    c += 1
        return c
