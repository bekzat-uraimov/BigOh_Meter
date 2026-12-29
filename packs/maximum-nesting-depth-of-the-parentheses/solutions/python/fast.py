class Solution:
    def maxDepth(self, s):
        d = best = 0
        for ch in s:
            if ch == '(':
                d += 1
                best = max(best, d)
            elif ch == ')':
                d -= 1
        return best
