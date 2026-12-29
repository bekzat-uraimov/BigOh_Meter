class Solution:
    def connect(self, root):
        def collect(node, d, out):
            if node:
                if d == 0:
                    out.append(node)
                else:
                    collect(node.left, d - 1, out)
                    collect(node.right, d - 1, out)
        d = 0
        while True:
            nodes = []
            collect(root, d, nodes)
            if not nodes:
                return root
            for a, b in zip(nodes, nodes[1:]):
                a.next = b
            d += 1
