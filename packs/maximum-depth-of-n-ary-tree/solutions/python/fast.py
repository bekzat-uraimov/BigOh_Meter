class Solution:
    def maxDepth(self, root):
        d, level = 0, [root] if root else []
        while level:
            d += 1
            level = [c for x in level for c in x.children]
        return d
