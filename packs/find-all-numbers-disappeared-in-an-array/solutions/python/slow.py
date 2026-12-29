class Solution:
    def findDisappearedNumbers(self, nums):
        return [x for x in range(1, len(nums) + 1) if x not in nums]
