class Solution:
    def averageOfLevels(self, root):
        out, level = [], [root]
        while level:
            out.append(sum(x.val for x in level) / len(level))
            level = [c for x in level for c in (x.left, x.right) if c]
        return out
