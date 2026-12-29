class Solution:
    def longestValidParentheses(self, s):
        best = 0
        for i in range(len(s)):
            d = 0
            for j in range(i, len(s)):
                d += 1 if s[j] == '(' else -1
                if d < 0:
                    break
                if d == 0:
                    best = max(best, j - i + 1)
        return best
