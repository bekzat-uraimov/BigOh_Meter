class Solution:
    def goodNodes(self, root):
        def go(node, path):
            if not node:
                return 0
            path = path + [node.val]
            return int(node.val == max(path)) + go(node.left, path) + go(node.right, path)
        return go(root, [])
