class Solution:
    def maxCoins(self, nums):
        if not nums:
            return 0
        a = [1] + nums + [1]
        return max(a[i] * a[i + 1] * a[i + 2] + self.maxCoins(nums[:i] + nums[i + 1:]) for i in range(len(nums)))
