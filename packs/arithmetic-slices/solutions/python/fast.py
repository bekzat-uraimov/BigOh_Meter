class Solution:
    def numberOfArithmeticSlices(self, nums):
        c = run = 0
        for i in range(2, len(nums)):
            run = run + 1 if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] else 0
            c += run
        return c
