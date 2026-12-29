class Solution:
    def countOdds(self, low, high):
        c = 0
        for x in range(low, high + 1):
            c += x % 2
        return c
