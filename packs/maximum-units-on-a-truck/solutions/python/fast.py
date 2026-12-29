class Solution:
    def maximumUnits(self, boxTypes, truckSize):
        cnt, total = [0] * 1001, 0
        for c, u in boxTypes:
            cnt[u] += c
        for u in range(1000, 0, -1):
            k = min(cnt[u], truckSize)
            total += k * u
            truckSize -= k
            if not truckSize:
                break
        return total
