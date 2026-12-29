class Solution:
    def singleNonDuplicate(self, nums):
        x = 0
        for v in nums:
            x ^= v
        return x
