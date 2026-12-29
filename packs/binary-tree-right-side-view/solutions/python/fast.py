class Solution:
    def rightSideView(self, root):
        out = []
        def go(node, d):
            if node:
                if d == len(out):
                    out.append(node.val)
                go(node.right, d + 1)
                go(node.left, d + 1)
        go(root, 0)
        return out
