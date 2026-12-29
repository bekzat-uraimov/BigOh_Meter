class Solution:
    def findTargetSumWays(self, nums, target):
        def go(i, left):
            if i == len(nums):
                return int(left == 0)
            return go(i + 1, left - nums[i]) + go(i + 1, left + nums[i])
        return go(0, target)
