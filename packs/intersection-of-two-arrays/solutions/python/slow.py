class Solution:
    def intersection(self, nums1, nums2):
        out = []
        for x in nums1:
            if x in nums2 and x not in out:
                out.append(x)
        return out
