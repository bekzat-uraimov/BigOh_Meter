class Solution:
    def firstMissingPositive(self, nums):
        x = 1
        while x in nums:
            x += 1
        return x
