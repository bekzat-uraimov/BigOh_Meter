class Solution:
    def reorganizeString(self, s):
        left, res = list(s), ''
        while left:
            ok = [ch for ch in set(left) if not res or res[-1] != ch]
            if not ok:
                return ''
            ch = max(ok, key=lambda c: (left.count(c), c))
            left.remove(ch)
            res = res + ch
        return res
