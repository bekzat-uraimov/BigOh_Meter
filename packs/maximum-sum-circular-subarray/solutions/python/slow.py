class Solution:
    def maxSubarraySumCircular(self, nums):
        n, best = len(nums), nums[0]
        for i in range(n):
            s = 0
            for k in range(n):
                s += nums[(i + k) % n]
                best = max(best, s)
        return best
