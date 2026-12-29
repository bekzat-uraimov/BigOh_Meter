class Solution:
    def minAddToMakeValid(self, s):
        while '()' in s:
            s = s.replace('()', '', 1)
        return len(s)
