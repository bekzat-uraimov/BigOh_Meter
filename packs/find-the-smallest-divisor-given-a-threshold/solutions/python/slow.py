class Solution:
    def smallestDivisor(self, nums, threshold):
        d = 1
        while sum((x + d - 1) // d for x in nums) > threshold:
            d += 1
        return d
