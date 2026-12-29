class Solution:
    def generateParenthesis(self, n):
        out = []
        for p in itertools.product('()', repeat=2 * n):
            d = 0
            for ch in p:
                d += 1 if ch == '(' else -1
                if d < 0:
                    break
            if d == 0:
                out.append(''.join(p))
        return out
