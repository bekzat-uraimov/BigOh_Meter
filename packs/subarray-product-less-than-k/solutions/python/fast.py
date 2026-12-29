class Solution:
    def numSubarrayProductLessThanK(self, nums, k):
        if k < 2:
            return 0
        l, p, c = 0, 1, 0
        for r, x in enumerate(nums):
            p *= x
            while p >= k:
                p //= nums[l]
                l += 1
            c += r - l + 1
        return c
