class Solution:
    def validPath(self, n, edges, source, destination):
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        seen, st = [False] * n, [source]
        seen[source] = True
        while st:
            x = st.pop()
            if x == destination:
                return True
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    st.append(y)
        return False
