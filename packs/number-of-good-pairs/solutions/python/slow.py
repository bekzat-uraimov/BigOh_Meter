class Solution:
    def numIdenticalPairs(self, nums):
        return sum(nums[i] == nums[j] for i in range(len(nums)) for j in range(i))
