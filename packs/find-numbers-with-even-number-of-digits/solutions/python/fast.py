class Solution:
    def findNumbers(self, nums):
        c = 0
        for x in nums:
            c += len(str(x)) % 2 == 0
        return c
