class Solution:
    def minRemoveToMakeValid(self, s):
        while True:
            d, last, bad = 0, [], -1
            for i, ch in enumerate(s):
                if ch == '(':
                    last.append(i)
                elif ch == ')':
                    if not last:
                        bad = i
                        break
                    last.pop()
            if bad < 0:
                if not last:
                    return s
                bad = last[-1]
            s = s[:bad] + s[bad + 1:]
