class Solution:
    def longestValidParentheses(self, s):
        best = 0
        for seq, opener in ((s, '('), (reversed(s), ')')):
            a = b = 0
            for ch in seq:
                if ch == opener:
                    a += 1
                else:
                    b += 1
                if a == b:
                    best = max(best, 2 * a)
                elif b > a:
                    a = b = 0
        return best
