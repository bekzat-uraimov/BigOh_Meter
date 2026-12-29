class Solution:
    def findPairs(self, nums, k):
        out = set()
        for i in range(len(nums)):
            for j in range(i):
                if abs(nums[i] - nums[j]) == k:
                    out.add((min(nums[i], nums[j]), max(nums[i], nums[j])))
        return len(out)
