class Solution:
    def smallerNumbersThanCurrent(self, nums):
        return [sum(y < x for y in nums) for x in nums]
