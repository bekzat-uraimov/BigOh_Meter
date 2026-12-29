class Solution:
    def maxScore(self, cardPoints, k):
        def go(l, r, k):
            if k == 0:
                return 0
            return max(cardPoints[l] + go(l + 1, r, k - 1), cardPoints[r] + go(l, r - 1, k - 1))
        return go(0, len(cardPoints) - 1, k)
