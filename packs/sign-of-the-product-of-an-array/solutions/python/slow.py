class Solution:
    def arraySign(self, nums):
        p = 1
        for x in nums:
            p *= x
        return (p > 0) - (p < 0)
