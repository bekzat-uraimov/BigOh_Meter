class Solution:
    def flatten(self, root):
        while root:
            if root.left:
                p = root.left
                while p.right:
                    p = p.right
                p.right, root.right, root.left = root.right, root.left, None
            root = root.right
