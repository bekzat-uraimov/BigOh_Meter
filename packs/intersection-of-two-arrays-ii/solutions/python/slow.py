class Solution:
    def intersect(self, nums1, nums2):
        pool, out = list(nums2), []
        for x in nums1:
            if x in pool:
                pool.remove(x)
                out.append(x)
        return out
