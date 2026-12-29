class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        inf = float('inf')
        dist = [inf] * n
        dist[src] = 0
        for _ in range(k + 1):
            new = dist[:]
            for a, b, w in flights:
                if dist[a] + w < new[b]:
                    new[b] = dist[a] + w
            dist = new
        return dist[dst] if dist[dst] < inf else -1
