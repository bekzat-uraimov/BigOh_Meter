class Solution:
    def findMaxLength(self, nums):
        best = 0
        for i in range(len(nums)):
            s = 0
            for j in range(i, len(nums)):
                s += 1 if nums[j] else -1
                if s == 0:
                    best = max(best, j - i + 1)
        return best
