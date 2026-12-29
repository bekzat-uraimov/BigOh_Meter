class Solution:
    def findRedundantConnection(self, edges):
        adj = defaultdict(list)
        for a, b in edges:
            seen, st = {a}, [a]
            while st:
                for y in adj[st.pop()]:
                    if y not in seen:
                        seen.add(y)
                        st.append(y)
            if b in seen:
                return [a, b]
            adj[a].append(b)
            adj[b].append(a)
