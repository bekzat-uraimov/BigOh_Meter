class Solution:
    def connect(self, root):
        def collect(node, d):
            if not node:
                return []
            return [node] if d == 0 else collect(node.left, d - 1) + collect(node.right, d - 1)
        d = 0
        while True:
            nodes = collect(root, d)
            if not nodes:
                return root
            for a, b in zip(nodes, nodes[1:]):
                a.next = b
            d += 1
