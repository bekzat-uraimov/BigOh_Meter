class Solution:
    def isMatch(self, s, p):
        i = j = 0
        star = -1
        while i < len(s):
            if j < len(p) and p[j] == '*':
                star, mark = j, i
                j += 1
            elif j < len(p) and p[j] in ('?', s[i]):
                i += 1
                j += 1
            elif star >= 0:
                mark += 1
                i, j = mark, star + 1
            else:
                return False
        return all(ch == '*' for ch in p[j:])
