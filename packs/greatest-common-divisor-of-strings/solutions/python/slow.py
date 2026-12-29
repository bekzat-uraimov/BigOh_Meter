class Solution:
    def gcdOfStrings(self, str1, str2):
        for k in range(min(len(str1), len(str2)), 0, -1):
            p, q, r = str1[:k], str1, str2
            while q.startswith(p):
                q = q[k:]
            while r.startswith(p):
                r = r[k:]
            if not q and not r:
                return p
        return ''
