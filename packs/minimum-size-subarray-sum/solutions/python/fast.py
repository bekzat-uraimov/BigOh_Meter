class Solution:
    def minSubArrayLen(self, target, nums):
        l = s = 0
        best = len(nums) + 1
        for r, x in enumerate(nums):
            s += x
            while s >= target:
                best = min(best, r - l + 1)
                s -= nums[l]
                l += 1
        return best if best <= len(nums) else 0
