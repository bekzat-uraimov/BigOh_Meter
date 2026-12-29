class Solution:
    def maxPoints(self, points):
        best = 1
        for i, (x, y) in enumerate(points):
            cnt = defaultdict(int)
            for a, b in points[i + 1:]:
                dx, dy = a - x, b - y
                g = math.gcd(dx, dy)
                if dx < 0 or (dx == 0 and dy < 0):
                    g = -g
                key = (dx // g, dy // g)
                cnt[key] += 1
                best = max(best, cnt[key] + 1)
        return best
