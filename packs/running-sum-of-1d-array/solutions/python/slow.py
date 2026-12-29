class Solution:
    def runningSum(self, nums):
        out = []
        for i in range(len(nums)):
            s = 0
            for j in range(i + 1):
                s += nums[j]
            out.append(s)
        return out
