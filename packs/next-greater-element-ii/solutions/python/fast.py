class Solution:
    def nextGreaterElements(self, nums):
        n = len(nums)
        out, st = [-1] * n, []
        for i in range(2 * n):
            x = nums[i % n]
            while st and nums[st[-1]] < x:
                out[st.pop()] = x
            if i < n:
                st.append(i)
        return out
