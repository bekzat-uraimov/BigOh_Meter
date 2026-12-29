class Solution:
    def maxPoints(self, points):
        n = len(points)
        best = 1
        for i in range(n):
            for j in range(i + 1, n):
                (a, b), (c, d) = points[i], points[j]
                k = sum((c - a) * (y - b) == (d - b) * (x - a) for x, y in points)
                best = max(best, k)
        return best
