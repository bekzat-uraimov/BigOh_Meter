class Solution:
    def zigzagLevelOrder(self, root):
        out, level = [], [root] if root else []
        while level:
            vals = [x.val for x in level]
            out.append(vals[::-1] if len(out) % 2 else vals)
            level = [c for x in level for c in (x.left, x.right) if c]
        return out
