class Solution:
    def toLowerCase(self, s):
        up, low, res = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz', ''
        for c in s:
            k = -1
            for i in range(26):
                if up[i] == c:
                    k = i
            res = res + (low[k] if k >= 0 else c)
        return res
