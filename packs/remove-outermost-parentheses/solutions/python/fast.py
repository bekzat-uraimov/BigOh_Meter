class Solution:
    def removeOuterParentheses(self, s):
        out, d = [], 0
        for ch in s:
            if ch == ')':
                d -= 1
            if d:
                out.append(ch)
            if ch == '(':
                d += 1
        return ''.join(out)
