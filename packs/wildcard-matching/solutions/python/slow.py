class Solution:
    def isMatch(self, s, p):
        if not p:
            return not s
        if p[0] == '*':
            return self.isMatch(s, p[1:]) or (bool(s) and self.isMatch(s[1:], p))
        return bool(s) and p[0] in ('?', s[0]) and self.isMatch(s[1:], p[1:])
