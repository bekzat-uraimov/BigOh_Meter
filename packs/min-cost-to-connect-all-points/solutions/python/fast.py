class Solution:
    def minCostConnectPoints(self, points):
        dist, total = {i: float('inf') for i in range(1, len(points))}, 0
        x, y = points[0]
        while dist:
            best = None
            for i in dist:
                a, b = points[i]
                d = abs(a - x) + abs(b - y)
                if d < dist[i]:
                    dist[i] = d
                if best is None or dist[i] < dist[best]:
                    best = i
            total += dist.pop(best)
            x, y = points[best]
        return total
