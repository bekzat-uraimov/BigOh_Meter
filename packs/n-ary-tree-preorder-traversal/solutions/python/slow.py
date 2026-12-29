class Solution:
    def preorder(self, root):
        if not root:
            return []
        out = [root.val]
        for c in root.children:
            out = out + self.preorder(c)
        return out
