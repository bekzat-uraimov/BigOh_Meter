class Solution:
    def shuffle(self, nums, n):
        for i in range(n):
            x = nums[n + i]
            for j in range(n + i, 2 * i + 1, -1):
                nums[j] = nums[j - 1]
            nums[2 * i + 1] = x
        return nums
