class Solution:
    def maxPathSum(self, root):
        def down(node):
            if not node:
                return 0
            return max(0, node.val + max(down(node.left), down(node.right)))
        if not root:
            return float('-inf')
        here = root.val + down(root.left) + down(root.right)
        return max(here, self.maxPathSum(root.left), self.maxPathSum(root.right))
