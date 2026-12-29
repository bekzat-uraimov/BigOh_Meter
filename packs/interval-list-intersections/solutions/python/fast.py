class Solution:
    def intervalIntersection(self, firstList, secondList):
        i = j = 0
        out = []
        while i < len(firstList) and j < len(secondList):
            a, b = max(firstList[i][0], secondList[j][0]), min(firstList[i][1], secondList[j][1])
            if a <= b:
                out.append([a, b])
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1
        return out
