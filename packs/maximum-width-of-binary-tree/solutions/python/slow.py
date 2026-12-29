class Solution:
    def widthOfBinaryTree(self, root):
        paths = []
        def go(node, p):
            if node:
                paths.append(p)
                go(node.left, p + '0')
                go(node.right, p + '1')
        go(root, '1')
        best = 0
        for d in range(1, max(map(len, paths)) + 1):
            row = [int(p, 2) for p in paths if len(p) == d]
            best = max(best, max(row) - min(row) + 1)
        return best
