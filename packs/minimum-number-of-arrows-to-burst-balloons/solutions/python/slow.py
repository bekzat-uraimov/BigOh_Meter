class Solution:
    def findMinArrowShots(self, points):
        arrows = 0
        while points:
            x = points[0][1]
            for a, b in points:
                x = min(x, b)
            points = [p for p in points if p[0] > x]
            arrows += 1
        return arrows
