class Solution:
    def findMaxConsecutiveOnes(self, nums):
        best = cur = 0
        for x in nums:
            cur = cur + 1 if x else 0
            if cur > best:
                best = cur
        return best
