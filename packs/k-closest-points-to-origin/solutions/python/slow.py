class Solution:
    def kClosest(self, points, k):
        points, out = list(points), []
        for _ in range(k):
            best = min(points, key=lambda q: q[0] ** 2 + q[1] ** 2)
            points.remove(best)
            out.append(best)
        return out
