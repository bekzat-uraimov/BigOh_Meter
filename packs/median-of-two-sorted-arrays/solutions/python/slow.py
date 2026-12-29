class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        out, i, j = [], 0, 0
        while i < len(nums1) or j < len(nums2):
            if j == len(nums2) or (i < len(nums1) and nums1[i] <= nums2[j]):
                out.append(nums1[i])
                i += 1
            else:
                out.append(nums2[j])
                j += 1
        n = len(out)
        return float(out[n // 2]) if n % 2 else (out[n // 2 - 1] + out[n // 2]) / 2
