class Solution:
    def generateParenthesis(self, n):
        out = []
        def go(s, l, r):
            if r == n:
                out.append(s)
                return
            if l < n:
                go(s + '(', l + 1, r)
            if r < l:
                go(s + ')', l, r + 1)
        go('', 0, 0)
        return out
