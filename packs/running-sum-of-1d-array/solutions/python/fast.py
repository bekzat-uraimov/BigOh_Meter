class Solution:
    def runningSum(self, nums):
        s, out = 0, []
        for x in nums:
            s += x
            out.append(s)
        return out
