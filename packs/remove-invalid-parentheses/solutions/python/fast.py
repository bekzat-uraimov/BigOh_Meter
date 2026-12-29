class Solution:
    def removeInvalidParentheses(self, s):
        l = r = 0
        for ch in s:
            if ch == '(':
                l += 1
            elif ch == ')':
                if l:
                    l -= 1
                else:
                    r += 1
        out = set()
        def go(i, d, l, r, cur):
            if d < 0 or l < 0 or r < 0 or l + r > len(s) - i:
                return
            if i == len(s):
                if d == 0:
                    out.add(cur)
                return
            ch, j = s[i], i
            if ch not in '()':
                go(i + 1, d, l, r, cur + ch)
                return
            while j < len(s) and s[j] == ch:
                j += 1
            k = j - i
            for drop in range(k + 1):
                if ch == '(':
                    go(j, d + k - drop, l - drop, r, cur + ch * (k - drop))
                else:
                    go(j, d - k + drop, l, r - drop, cur + ch * (k - drop))
        go(0, 0, l, r, '')
        return list(out)
