class Solution:
    def searchRange(self, nums, target):
        def first(x):
            l, r = 0, len(nums)
            while l < r:
                m = (l + r) // 2
                if nums[m] < x:
                    l = m + 1
                else:
                    r = m
            return l
        a = first(target)
        if a == len(nums) or nums[a] != target:
            return [-1, -1]
        return [a, first(target + 1) - 1]
