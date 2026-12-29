class Solution:
    def isBipartite(self, graph):
        n = len(graph)
        for mask in range(1 << max(0, n - 1)):
            if all(mask >> a & 1 != mask >> b & 1 for a in range(n) for b in graph[a]):
                return True
        return False
