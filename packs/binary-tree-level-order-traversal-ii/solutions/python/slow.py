class Solution:
    def levelOrderBottom(self, root):
        def level(node, d):
            if not node:
                return []
            return [node.val] if d == 0 else level(node.left, d - 1) + level(node.right, d - 1)
        out, d = [], 0
        while True:
            vals = level(root, d)
            if not vals:
                return out
            out.insert(0, vals)
            d += 1
