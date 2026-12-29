class Solution:
    def findDuplicate(self, nums):
        for i in range(len(nums)):
            for j in range(i):
                if nums[i] == nums[j]:
                    return nums[i]
