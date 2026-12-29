class Solution:
    def findMinHeightTrees(self, n, edges):
        if n == 1:
            return [0]
        adj = [set() for _ in range(n)]
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        leaves = [i for i in range(n) if len(adj[i]) == 1]
        while n > 2:
            n -= len(leaves)
            nxt = []
            for x in leaves:
                y = adj[x].pop()
                adj[y].remove(x)
                if len(adj[y]) == 1:
                    nxt.append(y)
            leaves = nxt
        return leaves
