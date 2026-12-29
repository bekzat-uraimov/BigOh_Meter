class Solution:
    def intervalIntersection(self, firstList, secondList):
        return [[max(a, c), min(b, d)] for a, b in firstList for c, d in secondList if max(a, c) <= min(b, d)]
