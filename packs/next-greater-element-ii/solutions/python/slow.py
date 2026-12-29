class Solution:
    def nextGreaterElements(self, nums):
        n, out = len(nums), []
        for i in range(n):
            for k in range(1, n):
                if nums[(i + k) % n] > nums[i]:
                    out.append(nums[(i + k) % n])
                    break
            else:
                out.append(-1)
        return out
