class Solution:
    def distanceK(self, root, target, k):
        paths = []
        def go(node, path):
            if node:
                paths.append((node, path))
                go(node.left, path + 'L')
                go(node.right, path + 'R')
        go(root, '')
        t = next(p for x, p in paths if x is target)
        out = []
        for x, p in paths:
            c = 0
            while c < min(len(p), len(t)) and p[c] == t[c]:
                c += 1
            if len(p) + len(t) - 2 * c == k:
                out.append(x.val)
        return out
