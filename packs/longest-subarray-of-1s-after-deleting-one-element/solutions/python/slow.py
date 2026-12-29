class Solution:
    def longestSubarray(self, nums):
        best = 0
        for i in range(len(nums)):
            l, r = i - 1, i + 1
            while l >= 0 and nums[l]:
                l -= 1
            while r < len(nums) and nums[r]:
                r += 1
            best = max(best, r - l - 2)
        return best
