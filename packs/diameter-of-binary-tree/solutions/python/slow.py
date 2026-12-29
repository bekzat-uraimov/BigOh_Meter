class Solution:
    def diameterOfBinaryTree(self, root):
        def depth(node):
            return 1 + max(depth(node.left), depth(node.right)) if node else 0
        if not root:
            return 0
        return max(depth(root.left) + depth(root.right),
                   self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))
