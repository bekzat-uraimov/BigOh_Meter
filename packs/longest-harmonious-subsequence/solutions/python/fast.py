class Solution:
    def findLHS(self, nums):
        c = Counter(nums)
        return max((c[x] + c[x + 1] for x in c if x + 1 in c), default=0)
