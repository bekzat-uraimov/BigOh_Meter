class Solution:
    def minSubArrayLen(self, target, nums):
        best = len(nums) + 1
        for i in range(len(nums)):
            s = 0
            for j in range(i, len(nums)):
                s += nums[j]
                if s >= target:
                    best = min(best, j - i + 1)
                    break
        return best if best <= len(nums) else 0
