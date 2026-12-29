class Solution:
    def deleteNode(self, root, key):
        dummy = parent = TreeNode(0, root)
        x, side = root, 'left'
        while x and x.val != key:
            parent, side = x, 'left' if key < x.val else 'right'
            x = getattr(x, side)
        if x:
            if x.left and x.right:
                y = x.right
                while y.left:
                    y = y.left
                y.left = x.left
                x = x.right
            else:
                x = x.left or x.right
            setattr(parent, side, x)
        return dummy.left
