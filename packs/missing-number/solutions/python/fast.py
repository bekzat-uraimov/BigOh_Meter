class Solution:
    def missingNumber(self, nums):
        total = len(nums)
        for i, x in enumerate(nums):
            total += i - x
        return total
