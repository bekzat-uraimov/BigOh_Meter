class Solution:
    def maxLevelSum(self, root):
        def level(node, d):
            if not node:
                return []
            return [node.val] if d == 0 else level(node.left, d - 1) + level(node.right, d - 1)
        sums, d = [], 0
        while True:
            vals = level(root, d)
            if not vals:
                return sums.index(max(sums)) + 1
            sums.append(sum(vals))
            d += 1
