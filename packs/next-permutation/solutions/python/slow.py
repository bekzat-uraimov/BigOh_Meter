class Solution:
    def nextPermutation(self, nums):
        now, best = tuple(nums), None
        for p in itertools.permutations(nums):
            if p > now and (best is None or p < best):
                best = p
        nums[:] = best if best else sorted(nums)
