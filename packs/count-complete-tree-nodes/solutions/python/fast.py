class Solution:
    def countNodes(self, root):
        if not root:
            return 0
        l = r = 0
        a = b = root
        while a:
            l += 1
            a = a.left
        while b:
            r += 1
            b = b.right
        if l == r:
            return 2 ** l - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
