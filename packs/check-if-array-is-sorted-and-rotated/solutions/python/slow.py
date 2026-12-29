class Solution:
    def check(self, nums):
        key = sorted(nums)
        return any(nums[i:] + nums[:i] == key for i in range(len(nums)))
