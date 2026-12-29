class Solution:
    def constructMaximumBinaryTree(self, nums):
        if not nums:
            return None
        i = nums.index(max(nums))
        return TreeNode(nums[i], self.constructMaximumBinaryTree(nums[:i]), self.constructMaximumBinaryTree(nums[i + 1:]))
