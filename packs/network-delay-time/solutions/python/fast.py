class Solution:
    def networkDelayTime(self, times, n, k):
        adj = defaultdict(list)
        for a, b, w in times:
            adj[a].append((b, w))
        done, h = {}, [(0, k)]
        while h:
            d, x = heapq.heappop(h)
            if x not in done:
                done[x] = d
                for y, w in adj[x]:
                    if y not in done:
                        heapq.heappush(h, (d + w, y))
        return max(done.values()) if len(done) == n else -1
