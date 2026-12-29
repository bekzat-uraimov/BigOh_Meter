class Solution:
    def maxOperations(self, nums, k):
        wait, c = defaultdict(int), 0
        for x in nums:
            if wait[k - x]:
                wait[k - x] -= 1
                c += 1
            else:
                wait[x] += 1
        return c
