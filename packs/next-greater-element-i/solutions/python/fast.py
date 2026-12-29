class Solution:
    def nextGreaterElement(self, nums1, nums2):
        up, st = {}, []
        for x in nums2:
            while st and st[-1] < x:
                up[st.pop()] = x
            st.append(x)
        return [up.get(x, -1) for x in nums1]
