class Solution:
    def findErrorNums(self, nums):
        for x in nums:
            i = abs(x) - 1
            if nums[i] < 0:
                dup = i + 1
            else:
                nums[i] = -nums[i]
        for i, x in enumerate(nums):
            if x > 0:
                return [dup, i + 1]
