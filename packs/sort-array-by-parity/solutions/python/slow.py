class Solution:
    def sortArrayByParity(self, nums):
        for end in range(len(nums) - 1, 0, -1):
            for i in range(end):
                if nums[i] % 2 > nums[i + 1] % 2:
                    nums[i], nums[i + 1] = nums[i + 1], nums[i]
        return nums
