class Solution:
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        i = 0
        for size in s:
            if i < len(g) and g[i] <= size:
                i += 1
        return i
