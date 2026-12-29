class Solution:
    def rob(self, nums):
        def go(a, i):
            return 0 if i >= len(a) else max(go(a, i + 1), a[i] + go(a, i + 2))
        return max(nums[0], go(nums[1:], 0), go(nums[:-1], 0))
