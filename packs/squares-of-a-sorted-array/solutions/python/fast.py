class Solution:
    def sortedSquares(self, nums):
        l, r, out = 0, len(nums) - 1, [0] * len(nums)
        for k in range(len(nums) - 1, -1, -1):
            if -nums[l] > nums[r]:
                out[k] = nums[l] ** 2
                l += 1
            else:
                out[k] = nums[r] ** 2
                r -= 1
        return out
