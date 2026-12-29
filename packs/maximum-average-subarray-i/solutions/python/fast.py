class Solution:
    def findMaxAverage(self, nums, k):
        s = best = sum(nums[:k])
        for i in range(k, len(nums)):
            s += nums[i] - nums[i - k]
            if s > best:
                best = s
        return best / k
