class Solution:
    def isMonotonic(self, nums):
        n = len(nums)
        up = all(nums[j] <= nums[i] for i in range(n) for j in range(i))
        down = all(nums[j] >= nums[i] for i in range(n) for j in range(i))
        return up or down
