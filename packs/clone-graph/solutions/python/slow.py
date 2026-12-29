class Solution:
    def cloneGraph(self, node):
        if not node:
            return None
        pairs = [(node, Node(node.val))]
        def find(x):
            for a, b in pairs:
                if a is x:
                    return b
            return None
        i = 0
        while i < len(pairs):
            old, new = pairs[i]
            for y in old.neighbors:
                c = find(y)
                if c is None:
                    c = Node(y.val)
                    pairs.append((y, c))
                new.neighbors.append(c)
            i += 1
        return pairs[0][1]
