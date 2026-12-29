class Solution:
    def subarraySum(self, nums, k):
        total = 0
        for i in range(len(nums)):
            s = 0
            for j in range(i, len(nums)):
                s += nums[j]
                total += s == k
        return total
