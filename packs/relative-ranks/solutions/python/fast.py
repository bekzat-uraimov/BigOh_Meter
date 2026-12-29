class Solution:
    def findRelativeRanks(self, score):
        out = [''] * len(score)
        for r, i in enumerate(sorted(range(len(score)), key=lambda i: -score[i])):
            out[i] = ('Gold Medal', 'Silver Medal', 'Bronze Medal')[r] if r < 3 else str(r + 1)
        return out
