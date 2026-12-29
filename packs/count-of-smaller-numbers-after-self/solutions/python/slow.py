class Solution:
    def countSmaller(self, nums):
        out = []
        for i in range(len(nums)):
            c = 0
            for j in range(i + 1, len(nums)):
                c += nums[j] < nums[i]
            out.append(c)
        return out
