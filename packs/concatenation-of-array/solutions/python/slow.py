class Solution:
    def getConcatenation(self, nums):
        out = []
        for i in range(2 * len(nums)):
            out = out + [nums[i % len(nums)]]
        return out
