class Solution:
    def zigzagLevelOrder(self, root):
        def level(node, d, flip):
            if not node:
                return []
            if d == 0:
                return [node.val]
            a, b = level(node.left, d - 1, flip), level(node.right, d - 1, flip)
            return b + a if flip else a + b
        out, d = [], 0
        while True:
            vals = level(root, d, d % 2 == 1)
            if not vals:
                return out
            out.append(vals)
            d += 1
