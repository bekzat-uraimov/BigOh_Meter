class Solution:
    def minCostConnectPoints(self, points):
        inside, outside, total = [points[0]], points[1:], 0
        while outside:
            d, p = min((abs(a - x) + abs(b - y), [a, b]) for x, y in inside for a, b in outside)
            total += d
            outside.remove(p)
            inside.append(p)
        return total
