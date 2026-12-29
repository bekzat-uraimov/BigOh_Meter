class Solution:
    def arraySign(self, nums):
        s = 1
        for x in nums:
            if x == 0:
                return 0
            if x < 0:
                s = -s
        return s
