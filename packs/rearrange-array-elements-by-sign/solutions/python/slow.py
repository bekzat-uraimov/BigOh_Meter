class Solution:
    def rearrangeArray(self, nums):
        for i in range(len(nums)):
            j = i
            while (nums[j] > 0) != (i % 2 == 0):
                j += 1
            nums.insert(i, nums.pop(j))
        return nums
