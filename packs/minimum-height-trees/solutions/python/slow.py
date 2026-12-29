class Solution:
    def findMinHeightTrees(self, n, edges):
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        def height(r):
            h, level, seen = 0, [r], {r}
            while level:
                h += 1
                level = [y for x in level for y in adj[x] if y not in seen]
                seen.update(level)
            return h
        hs = [height(i) for i in range(n)]
        return [i for i, h in enumerate(hs) if h == min(hs)]
