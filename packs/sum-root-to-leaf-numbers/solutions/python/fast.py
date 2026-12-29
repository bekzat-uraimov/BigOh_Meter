class Solution:
    def sumNumbers(self, root):
        def go(node, x):
            if not node:
                return 0
            x = x * 10 + node.val
            if not node.left and not node.right:
                return x
            return go(node.left, x) + go(node.right, x)
        return go(root, 0)
