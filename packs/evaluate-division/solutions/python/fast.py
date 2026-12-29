class Solution:
    def calcEquation(self, equations, values, queries):
        parent, ratio = {}, {}
        def find(x):
            if parent[x] != x:
                p = parent[x]
                parent[x] = find(p)
                ratio[x] *= ratio[p]
            return parent[x]
        for (a, b), v in zip(equations, values):
            for x in (a, b):
                if x not in parent:
                    parent[x], ratio[x] = x, 1.0
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                ratio[ra] = v * ratio[b] / ratio[a]
        out = []
        for a, b in queries:
            if a not in parent or b not in parent or find(a) != find(b):
                out.append(-1.0)
            else:
                out.append(ratio[a] / ratio[b])
        return out
