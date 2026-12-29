class Solution:
    def invertTree(self, root):
        def at(node, depth):
            if not node:
                return []
            if depth == 0:
                return [node]
            return at(node.left, depth - 1) + at(node.right, depth - 1)

        depth = 0
        while level := at(root, depth):
            for node in level:
                node.left, node.right = node.right, node.left
            depth += 1
        return root
