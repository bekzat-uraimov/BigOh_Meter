class Solution:
    def minDepth(self, root):
        paths = []
        def go(node, path):
            if node:
                path = path + [node.val]
                if not node.left and not node.right:
                    paths.append(path)
                go(node.left, path)
                go(node.right, path)
        go(root, [])
        return min(map(len, paths)) if paths else 0
