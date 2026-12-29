class Solution:
    def removeInvalidParentheses(self, s):
        def ok(t):
            d = 0
            for ch in t:
                d += (ch == '(') - (ch == ')')
                if d < 0:
                    return False
            return d == 0
        idx = [i for i, ch in enumerate(s) if ch in '()']
        for k in range(len(idx) + 1):
            found = set()
            for drop in itertools.combinations(idx, k):
                t = ''.join(ch for i, ch in enumerate(s) if i not in drop)
                if ok(t):
                    found.add(t)
            if found:
                return list(found)
