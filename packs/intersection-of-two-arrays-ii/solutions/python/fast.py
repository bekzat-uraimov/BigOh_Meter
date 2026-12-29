class Solution:
    def intersect(self, nums1, nums2):
        cnt, out = Counter(nums1), []
        for x in nums2:
            if cnt[x] > 0:
                cnt[x] -= 1
                out.append(x)
        return out
