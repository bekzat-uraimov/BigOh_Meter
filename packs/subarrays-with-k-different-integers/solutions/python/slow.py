class Solution:
    def subarraysWithKDistinct(self, nums, k):
        c = 0
        for i in range(len(nums)):
            seen = set()
            for j in range(i, len(nums)):
                seen.add(nums[j])
                if len(seen) > k:
                    break
                c += len(seen) == k
        return c
