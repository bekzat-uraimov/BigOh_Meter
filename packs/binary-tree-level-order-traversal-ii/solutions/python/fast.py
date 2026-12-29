class Solution:
    def levelOrderBottom(self, root):
        out, level = [], [root] if root else []
        while level:
            out.append([x.val for x in level])
            level = [c for x in level for c in (x.left, x.right) if c]
        return out[::-1]
