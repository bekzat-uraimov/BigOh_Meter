class Solution:
    def recoverTree(self, root):
        nodes = []
        def go(x):
            if x:
                go(x.left)
                nodes.append(x)
                go(x.right)
        go(root)
        for end in range(len(nodes) - 1, 0, -1):
            for i in range(end):
                if nodes[i].val > nodes[i + 1].val:
                    nodes[i].val, nodes[i + 1].val = nodes[i + 1].val, nodes[i].val
