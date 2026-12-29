class Solution:
    def findErrorNums(self, nums):
        for x in range(1, len(nums) + 1):
            c = nums.count(x)
            if c == 2:
                dup = x
            if c == 0:
                miss = x
        return [dup, miss]
