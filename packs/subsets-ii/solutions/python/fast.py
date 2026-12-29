class Solution:
    def subsetsWithDup(self, nums):
        nums.sort()
        out, start = [[]], 0
        for i, x in enumerate(nums):
            begin = start if i and x == nums[i - 1] else 0
            start = len(out)
            out += [s + [x] for s in out[begin:start]]
        return out
