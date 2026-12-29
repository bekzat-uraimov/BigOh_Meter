class Solution:
    def postorder(self, root):
        if not root:
            return []
        out = []
        for c in root.children:
            out = out + self.postorder(c)
        return out + [root.val]
