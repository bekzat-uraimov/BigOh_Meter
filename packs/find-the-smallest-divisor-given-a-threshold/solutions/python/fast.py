class Solution:
    def smallestDivisor(self, nums, threshold):
        l, r = 1, max(nums)
        while l < r:
            m = (l + r) // 2
            if sum((x - 1) // m + 1 for x in nums) <= threshold:
                r = m
            else:
                l = m + 1
        return l
