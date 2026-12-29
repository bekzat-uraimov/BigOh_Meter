class Solution:
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        best, changed = [0.0] * n, True
        best[start_node] = 1.0
        while changed:
            changed = False
            for (a, b), p in zip(edges, succProb):
                for x, y in ((a, b), (b, a)):
                    if best[x] * p > best[y]:
                        best[y] = best[x] * p
                        changed = True
        return best[end_node]
