class Solution:
    def findNumbers(self, nums):
        c = 0
        for x in nums:
            d, limit = 1, 10
            for y in range(x + 1):
                if y == limit:
                    d += 1
                    limit *= 10
            c += d % 2 == 0
        return c
