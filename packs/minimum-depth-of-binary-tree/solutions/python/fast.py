class Solution:
    def minDepth(self, root):
        level, d = [root] if root else [], 1
        while level:
            nxt = []
            for x in level:
                if not x.left and not x.right:
                    return d
                nxt += [c for c in (x.left, x.right) if c]
            level, d = nxt, d + 1
        return 0
