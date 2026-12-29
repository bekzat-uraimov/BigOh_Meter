class Solution:
    def maxScore(self, cardPoints, k):
        s = best = sum(cardPoints[:k])
        for i in range(1, k + 1):
            s += cardPoints[-i] - cardPoints[k - i]
            if s > best:
                best = s
        return best
