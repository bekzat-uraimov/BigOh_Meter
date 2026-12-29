class Solution:
    def removeOuterParentheses(self, s):
        res = ''
        for i in range(len(s)):
            d = s[:i].count('(') - s[:i].count(')')
            if (s[i] == '(' and d > 0) or (s[i] == ')' and d > 1):
                res = res + s[i]
        return res
