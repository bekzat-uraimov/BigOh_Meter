class Solution:
    def verticalTraversal(self, root):
        def column(node, r, c):
            if not node:
                return []
            here = [(r, node.val)] if c == 0 else []
            return here + column(node.left, r + 1, c + 1) + column(node.right, r + 1, c - 1)
        def edge(node, d):
            return edge(node.left, d - 1) + [d] + edge(node.right, d + 1) if node else []
        ds = edge(root, 0)
        return [[v for _, v in sorted(column(root, 0, c))] for c in range(min(ds), max(ds) + 1)]
