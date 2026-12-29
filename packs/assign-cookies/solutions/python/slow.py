class Solution:
    def findContentChildren(self, g, s):
        c = 0
        for size in s:
            best = -1
            for i in range(len(g)):
                if 0 < g[i] <= size and (best < 0 or g[i] > g[best]):
                    best = i
            if best >= 0:
                g[best] = 0
                c += 1
        return c
