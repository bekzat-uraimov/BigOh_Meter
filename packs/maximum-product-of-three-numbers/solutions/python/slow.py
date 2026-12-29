class Solution:
    def maximumProduct(self, nums):
        n = len(nums)
        return max(nums[i] * nums[j] * nums[k] for i in range(n) for j in range(i) for k in range(j))
