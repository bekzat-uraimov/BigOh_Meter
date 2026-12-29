class Solution:
    def subarraysDivByK(self, nums, k):
        seen, s, c = [1] + [0] * (k - 1), 0, 0
        for x in nums:
            s = (s + x) % k
            c += seen[s]
            seen[s] += 1
        return c
