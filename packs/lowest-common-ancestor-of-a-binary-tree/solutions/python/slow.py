class Solution:
    def lowestCommonAncestor(self, root, p, q):
        def has(node, x):
            return bool(node) and (node is x or has(node.left, x) or has(node.right, x))
        while True:
            if has(root.left, p) and has(root.left, q):
                root = root.left
            elif has(root.right, p) and has(root.right, q):
                root = root.right
            else:
                return root
