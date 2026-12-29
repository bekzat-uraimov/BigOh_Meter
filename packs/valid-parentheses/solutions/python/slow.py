class Solution:
    def isValid(self, s):
        while True:
            t = s.replace('()', '').replace('[]', '').replace('{}', '')
            if t == s:
                return not s
            s = t
