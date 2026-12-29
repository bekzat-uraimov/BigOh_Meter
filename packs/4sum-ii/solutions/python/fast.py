class Solution:
    def fourSumCount(self, nums1, nums2, nums3, nums4):
        c = Counter(a + b for a in nums1 for b in nums2)
        return sum(c.get(-a - b, 0) for a in nums3 for b in nums4)
