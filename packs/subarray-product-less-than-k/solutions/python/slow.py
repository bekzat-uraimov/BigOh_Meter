class Solution:
    def numSubarrayProductLessThanK(self, nums, k):
        c = 0
        for i in range(len(nums)):
            p = 1
            for j in range(i, len(nums)):
                p *= nums[j]
                if p >= k:
                    break
                c += 1
        return c
