class Solution:
    def increasingTriplet(self, nums):
        for i in range(len(nums)):
            if any(nums[j] < nums[i] for j in range(i)) and any(nums[k] > nums[i] for k in range(i + 1, len(nums))):
                return True
        return False
