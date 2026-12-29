class Solution:
    def numberOfSubarrays(self, nums, k):
        seen, odd, c = [1] + [0] * len(nums), 0, 0
        for x in nums:
            odd += x & 1
            if odd >= k:
                c += seen[odd - k]
            seen[odd] += 1
        return c
