class Solution:
    def findUnsortedSubarray(self, nums):
        n, hi, lo, r, l = len(nums), nums[0], nums[-1], -1, 0
        for i in range(n):
            if nums[i] < hi:
                r = i
            else:
                hi = nums[i]
            j = n - 1 - i
            if nums[j] > lo:
                l = j
            else:
                lo = nums[j]
        return r - l + 1 if r >= 0 else 0
