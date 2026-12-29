class Solution:
    def maxSubarraySumCircular(self, nums):
        hi = lo = total = 0
        best, worst = nums[0], nums[0]
        for x in nums:
            hi = max(hi + x, x)
            best = max(best, hi)
            lo = min(lo + x, x)
            worst = min(worst, lo)
            total += x
        return best if best < 0 else max(best, total - worst)
