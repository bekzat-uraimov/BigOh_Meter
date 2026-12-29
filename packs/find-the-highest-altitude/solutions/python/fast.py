class Solution:
    def largestAltitude(self, gain):
        h = best = 0
        for g in gain:
            h += g
            if h > best:
                best = h
        return best
