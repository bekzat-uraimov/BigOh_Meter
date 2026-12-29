class Solution:
    def checkSubarraySum(self, nums, k):
        first, s = {0: -1}, 0
        for i, x in enumerate(nums):
            s = (s + x) % k
            if i - first.setdefault(s, i) > 1:
                return True
        return False
