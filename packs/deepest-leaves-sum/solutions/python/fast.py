class Solution:
    def deepestLeavesSum(self, root):
        level = [root]
        while level:
            last = level
            level = [c for x in level for c in (x.left, x.right) if c]
        return sum(x.val for x in last)
