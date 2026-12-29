class Solution:
    def findMaxConsecutiveOnes(self, nums):
        best = 0
        for i in range(len(nums)):
            j = i
            while j < len(nums) and nums[j]:
                j += 1
            best = max(best, j - i)
        return best
