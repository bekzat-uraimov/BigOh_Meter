class Solution:
    def longestSubarray(self, nums):
        l = zeros = 0
        for x in nums:
            zeros += x == 0
            if zeros > 1:
                zeros -= nums[l] == 0
                l += 1
        return len(nums) - l - 1
