class Solution:
    def sortArray(self, nums):
        if len(nums) < 2:
            return nums
        m = len(nums) // 2
        a, b = self.sortArray(nums[:m]), self.sortArray(nums[m:])
        out, i, j = [], 0, 0
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                out.append(a[i])
                i += 1
            else:
                out.append(b[j])
                j += 1
        return out + a[i:] + b[j:]
