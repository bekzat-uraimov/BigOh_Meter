class Solution:
    def removeStones(self, stones):
        p = {}
        def find(x):
            p.setdefault(x, x)
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for x, y in stones:
            p[find(x)] = find(~y)
        return len(stones) - len({find(x) for x, _ in stones})
