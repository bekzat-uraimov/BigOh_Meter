class Solution:
    def splitArray(self, nums, k):
        l, r = max(nums), sum(nums)
        while l < r:
            m = (l + r) // 2
            parts, s = 1, 0
            for x in nums:
                if s + x > m:
                    parts += 1
                    s = 0
                s += x
            if parts <= k:
                r = m
            else:
                l = m + 1
        return l
