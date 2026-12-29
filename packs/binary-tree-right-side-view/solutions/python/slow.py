class Solution:
    def rightSideView(self, root):
        def level(node, d):
            if not node:
                return []
            return [node.val] if d == 0 else level(node.left, d - 1) + level(node.right, d - 1)
        out, d = [], 0
        while True:
            vals = level(root, d)
            if not vals:
                return out
            out.append(vals[-1])
            d += 1
