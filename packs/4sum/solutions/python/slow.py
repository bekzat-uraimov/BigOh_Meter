class Solution:
    def fourSum(self, nums, target):
        out = set()
        for q in itertools.combinations(nums, 4):
            if sum(q) == target:
                out.add(tuple(sorted(q)))
        return [list(q) for q in out]
