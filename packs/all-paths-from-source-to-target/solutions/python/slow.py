class Solution:
    def allPathsSourceTarget(self, graph):
        n, out = len(graph), []
        for mask in range(1 << (n - 2)):
            p = [0] + [i + 1 for i in range(n - 2) if mask >> i & 1] + [n - 1]
            for q in itertools.permutations(p[1:-1]) if n < 6 else [p[1:-1]]:
                r = [0] + list(q) + [n - 1]
                if all(b in graph[a] for a, b in zip(r, r[1:])):
                    out.append(r)
        return out
