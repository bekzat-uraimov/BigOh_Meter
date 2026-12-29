class Solution:
    def kSmallestPairs(self, nums1, nums2, k):
        pairs = [[a, b] for a in nums1 for b in nums2]
        pairs.sort(key=lambda p: p[0] + p[1])
        return pairs[:k]
