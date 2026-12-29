class Solution:
    def subsetsWithDup(self, nums):
        out = set()
        for mask in range(1 << len(nums)):
            out.add(tuple(sorted(x for i, x in enumerate(nums) if mask >> i & 1)))
        return [list(t) for t in out]
