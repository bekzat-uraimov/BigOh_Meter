class Solution:
    def minCut(self, s):
        n = len(s)
        cut = list(range(-1, n))
        for i in range(n):
            for r in (i, i + 1):
                l, e = i, r
                while l >= 0 and e < n and s[l] == s[e]:
                    if cut[l] + 1 < cut[e + 1]:
                        cut[e + 1] = cut[l] + 1
                    l -= 1
                    e += 1
        return cut[n]
