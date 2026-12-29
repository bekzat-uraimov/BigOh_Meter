class Solution:
    def nextGreaterElement(self, nums1, nums2):
        out = []
        for x in nums1:
            found, res = False, -1
            for y in nums2:
                if y == x:
                    found = True
                elif found and y > x:
                    res = y
                    break
            out.append(res)
        return out
