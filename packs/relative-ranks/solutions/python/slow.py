class Solution:
    def findRelativeRanks(self, score):
        out = []
        for x in score:
            r = sum(1 for y in score if y > x)
            out.append(['Gold Medal', 'Silver Medal', 'Bronze Medal'][r] if r < 3 else str(r + 1))
        return out
