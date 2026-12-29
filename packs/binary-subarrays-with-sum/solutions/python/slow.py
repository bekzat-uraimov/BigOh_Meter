class Solution:
    def numSubarraysWithSum(self, nums, goal):
        c = 0
        for i in range(len(nums)):
            s = 0
            for j in range(i, len(nums)):
                s += nums[j]
                c += s == goal
        return c
