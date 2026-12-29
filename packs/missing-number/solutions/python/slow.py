class Solution:
    def missingNumber(self, nums):
        for x in range(len(nums) + 1):
            for y in nums:
                if x == y:
                    break
            else:
                return x
