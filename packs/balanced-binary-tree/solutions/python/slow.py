class Solution:
    def isBalanced(self, root):
        def h(x):
            return 1 + max(h(x.left), h(x.right)) if x else 0
        if not root:
            return True
        return abs(h(root.left) - h(root.right)) < 2 and self.isBalanced(root.left) and self.isBalanced(root.right)
