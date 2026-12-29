class Solution:
    def maximumUnits(self, boxTypes, truckSize):
        a, total = list(boxTypes), 0
        while a and truckSize:
            best = max(a, key=lambda x: x[1])
            a.remove(best)
            k = min(best[0], truckSize)
            total += k * best[1]
            truckSize -= k
        return total
