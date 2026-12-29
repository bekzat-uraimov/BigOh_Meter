class Solution:
    def levelOrder(self, root):
        def level(x, d):
            if d == 0:
                return [x.val]
            return [v for c in x.children for v in level(c, d - 1)]
        out, d = [], 0
        while root:
            vals = level(root, d)
            if not vals:
                break
            out.append(vals)
            d += 1
        return out
