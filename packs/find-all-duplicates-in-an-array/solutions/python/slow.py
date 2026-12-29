class Solution:
    def findDuplicates(self, nums):
        return [nums[i] for i in range(len(nums)) if nums[i] in nums[:i]]
