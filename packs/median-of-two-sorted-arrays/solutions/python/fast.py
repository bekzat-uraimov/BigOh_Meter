class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
        half, inf = (len(a) + len(b) + 1) // 2, float('inf')
        l, r = 0, len(a)
        while True:
            i = (l + r) // 2
            j = half - i
            al = a[i - 1] if i else -inf
            ar = a[i] if i < len(a) else inf
            bl = b[j - 1] if j else -inf
            br = b[j] if j < len(b) else inf
            if al > br:
                r = i - 1
            elif bl > ar:
                l = i + 1
            elif (len(a) + len(b)) % 2:
                return float(max(al, bl))
            else:
                return (max(al, bl) + min(ar, br)) / 2
