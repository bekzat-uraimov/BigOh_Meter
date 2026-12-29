class Solution:
    def numIdenticalPairs(self, nums):
        seen, total = defaultdict(int), 0
        for x in nums:
            total += seen[x]
            seen[x] += 1
        return total
