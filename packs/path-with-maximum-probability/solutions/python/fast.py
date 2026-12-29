class Solution:
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        adj = [[] for _ in range(n)]
        for (a, b), p in zip(edges, succProb):
            adj[a].append((b, p))
            adj[b].append((a, p))
        done, h = [False] * n, [(-1.0, start_node)]
        while h:
            q, x = heapq.heappop(h)
            if x == end_node:
                return -q
            if not done[x]:
                done[x] = True
                for y, p in adj[x]:
                    if not done[y] and p:
                        heapq.heappush(h, (q * p, y))
        return 0.0
