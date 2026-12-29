class Solution:
    def numSubarraysWithSum(self, nums, goal):
        def at_most(g):
            if g < 0:
                return 0
            l = s = c = 0
            for r, x in enumerate(nums):
                s += x
                while s > g:
                    s -= nums[l]
                    l += 1
                c += r - l + 1
            return c
        return at_most(goal) - at_most(goal - 1)
