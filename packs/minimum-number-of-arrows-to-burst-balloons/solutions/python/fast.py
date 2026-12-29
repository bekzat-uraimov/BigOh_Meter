class Solution:
    def findMinArrowShots(self, points):
        points.sort(key=lambda p: p[1])
        arrows, last = 0, float('-inf')
        for a, b in points:
            if a > last:
                arrows += 1
                last = b
        return arrows
