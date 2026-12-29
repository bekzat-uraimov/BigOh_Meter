class Solution:
    def findUnsortedSubarray(self, nums):
        l, r = len(nums), -1
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[j] < nums[i]:
                    l, r = min(l, i), max(r, j)
        return r - l + 1 if r >= 0 else 0
