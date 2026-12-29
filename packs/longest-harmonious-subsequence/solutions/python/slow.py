class Solution:
    def findLHS(self, nums):
        best = 0
        for x in nums:
            a = b = 0
            for y in nums:
                a += y == x
                b += y == x + 1
            if b:
                best = max(best, a + b)
        return best
