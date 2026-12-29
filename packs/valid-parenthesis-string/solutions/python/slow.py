class Solution:
    def checkValidString(self, s):
        def go(i, d):
            if d < 0:
                return False
            if i == len(s):
                return d == 0
            if s[i] == '(':
                return go(i + 1, d + 1)
            if s[i] == ')':
                return go(i + 1, d - 1)
            return go(i + 1, d) or go(i + 1, d + 1) or go(i + 1, d - 1)
        return go(0, 0)
