class Solution:
    def networkDelayTime(self, times, n, k):
        dist = {k: 0}
        changed = True
        while changed:
            changed = False
            for a, b, w in times:
                if a in dist and dist[a] + w < dist.get(b, float('inf')):
                    dist[b] = dist[a] + w
                    changed = True
        return max(dist.values()) if len(dist) == n else -1
