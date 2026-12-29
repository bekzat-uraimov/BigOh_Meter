class Solution:
    def isMonotonic(self, nums):
        up = down = True
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                down = False
            elif nums[i] < nums[i - 1]:
                up = False
            if not up and not down:
                return False
        return True
