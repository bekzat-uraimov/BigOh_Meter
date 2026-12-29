class Solution:
    def findLength(self, nums1, nums2):
        dp, best = [0] * (len(nums2) + 1), 0
        for x in nums1:
            new = [0]
            for j, y in enumerate(nums2):
                new.append(dp[j] + 1 if x == y else 0)
            dp = new
            best = max(best, max(dp))
        return best
