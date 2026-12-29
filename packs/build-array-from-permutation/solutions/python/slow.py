class Solution:
    def buildArray(self, nums):
        out = []
        for x in nums:
            out = out + [nums[x]]
        return out
