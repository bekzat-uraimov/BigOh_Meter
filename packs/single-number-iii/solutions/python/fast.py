class Solution:
    def singleNumber(self, nums):
        x = 0
        for v in nums:
            x ^= v
        bit, a = x & -x, 0
        for v in nums:
            if v & bit:
                a ^= v
        return [a, a ^ x]
