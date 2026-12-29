class Solution:
    def maxScore(self, s):
        best = 0
        for cut in range(1, len(s)):
            score = 0
            for i in range(len(s)):
                score += s[i] == ('0' if i < cut else '1')
            best = max(best, score)
        return best
