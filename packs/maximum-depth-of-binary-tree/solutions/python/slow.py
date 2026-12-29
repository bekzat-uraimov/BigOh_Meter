class Solution:
    def maxDepth(self, root):
        def exists(node, d):
            if not node:
                return False
            if d == 1:
                return True
            return exists(node.left, d - 1) or exists(node.right, d - 1)
        d = 0
        while exists(root, d + 1):
            d += 1
        return d
