class Solution:
    def permute(self, nums):
        out = []
        def go(i):
            if i == len(nums):
                out.append(nums[:])
                return
            for j in range(i, len(nums)):
                nums[i], nums[j] = nums[j], nums[i]
                go(i + 1)
                nums[i], nums[j] = nums[j], nums[i]
        go(0)
        return out
