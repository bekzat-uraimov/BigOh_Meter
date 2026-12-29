class Solution:
    def numberOfArithmeticSlices(self, nums):
        c = 0
        for i in range(len(nums) - 2):
            j = i + 2
            while j < len(nums) and nums[j] - nums[j - 1] == nums[i + 1] - nums[i]:
                c += 1
                j += 1
        return c
