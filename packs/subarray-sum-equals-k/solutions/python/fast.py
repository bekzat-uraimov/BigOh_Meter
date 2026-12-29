class Solution:
    def subarraySum(self, nums, k):
        seen, s, total = defaultdict(int), 0, 0
        seen[0] = 1
        for x in nums:
            s += x
            total += seen[s - k]
            seen[s] += 1
        return total
