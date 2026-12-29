class Solution:
    def deepestLeavesSum(self, root):
        def level(node, d):
            if not node:
                return []
            return [node.val] if d == 0 else level(node.left, d - 1) + level(node.right, d - 1)
        vals, d = [root.val], 1
        while True:
            nxt = level(root, d)
            if not nxt:
                return sum(vals)
            vals, d = nxt, d + 1
