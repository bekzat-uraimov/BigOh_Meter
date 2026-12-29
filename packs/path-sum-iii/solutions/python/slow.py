class Solution:
    def pathSum(self, root, targetSum):
        def start(node, left):
            if not node:
                return 0
            left -= node.val
            return int(left == 0) + start(node.left, left) + start(node.right, left)
        if not root:
            return 0
        return start(root, targetSum) + self.pathSum(root.left, targetSum) + self.pathSum(root.right, targetSum)
