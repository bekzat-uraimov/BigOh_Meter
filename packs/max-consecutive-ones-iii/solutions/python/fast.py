class Solution:
    def longestOnes(self, nums, k):
        l = 0
        for x in nums:
            k -= 1 - x
            if k < 0:
                k += 1 - nums[l]
                l += 1
        return len(nums) - l
