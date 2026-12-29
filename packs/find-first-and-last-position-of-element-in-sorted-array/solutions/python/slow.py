class Solution:
    def searchRange(self, nums, target):
        a = b = -1
        for i in range(len(nums)):
            if nums[i] == target:
                if a < 0:
                    a = i
                b = i
        return [a, b]
