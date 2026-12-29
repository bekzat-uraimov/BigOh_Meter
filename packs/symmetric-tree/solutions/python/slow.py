class Solution:
    def isSymmetric(self, root):
        def flip(node):
            if not node:
                return None
            return TreeNode(node.val, flip(node.right), flip(node.left))
        def text(node):
            return [None] if not node else [node.val] + text(node.left) + text(node.right)
        return text(root) == text(flip(root))
