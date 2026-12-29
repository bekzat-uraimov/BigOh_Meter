class Solution:
    def sortedArrayToBST(self, nums):
        if not nums:
            return None
        m = len(nums) // 2
        left = [nums[i] for i in range(m)]
        right = [nums[i] for i in range(m + 1, len(nums))]
        return TreeNode(nums[m], self.sortedArrayToBST(left), self.sortedArrayToBST(right))
