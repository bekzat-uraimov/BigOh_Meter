class Solution:
    def numberOfSubarrays(self, nums, k):
        c = 0
        for i in range(len(nums)):
            odd = 0
            for j in range(i, len(nums)):
                odd += nums[j] % 2
                c += odd == k
        return c
