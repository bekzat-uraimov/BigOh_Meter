class Solution:
    def rob(self, nums):
        def line(a):
            p = q = 0
            for x in a:
                p, q = q, max(q, p + x)
            return q
        return max(nums[0], line(nums[1:]), line(nums[:-1]))
