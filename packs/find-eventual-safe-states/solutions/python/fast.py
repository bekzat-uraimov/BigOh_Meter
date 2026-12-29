class Solution:
    def eventualSafeNodes(self, graph):
        out_deg, back = [len(x) for x in graph], [[] for _ in graph]
        for i, x in enumerate(graph):
            for j in x:
                back[j].append(i)
        q = [i for i, d in enumerate(out_deg) if d == 0]
        for x in q:
            for y in back[x]:
                out_deg[y] -= 1
                if out_deg[y] == 0:
                    q.append(y)
        return sorted(q)
