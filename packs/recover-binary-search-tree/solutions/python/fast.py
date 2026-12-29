class Solution:
    def recoverTree(self, root):
        a = b = prev = None
        while root:
            if root.left:
                p = root.left
                while p.right and p.right is not root:
                    p = p.right
                if not p.right:
                    p.right, root = root, root.left
                    continue
                p.right = None
            if prev and prev.val > root.val:
                if not a:
                    a = prev
                b = root
            prev, root = root, root.right
        a.val, b.val = b.val, a.val
