class Solution:
    def maxAncestorDiff(self, root):
        def far(node, v):
            if not node:
                return 0
            return max(abs(node.val - v), far(node.left, v), far(node.right, v))
        if not root:
            return 0
        return max(far(root, root.val), self.maxAncestorDiff(root.left), self.maxAncestorDiff(root.right))
