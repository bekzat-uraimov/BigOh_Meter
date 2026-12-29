class Solution:
    def flatten(self, root):
        def pre(node):
            return [node] + pre(node.left) + pre(node.right) if node else []
        nodes = pre(root)
        for i, node in enumerate(nodes):
            node.left = None
            node.right = nodes[i + 1] if i + 1 < len(nodes) else None
