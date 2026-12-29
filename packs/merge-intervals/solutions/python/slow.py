class Solution:
    def merge(self, intervals):
        out = []
        for a, b in intervals:
            rest = []
            for c, d in out:
                if c <= b and a <= d:
                    a, b = min(a, c), max(b, d)
                else:
                    rest.append([c, d])
            out = rest + [[a, b]]
        return out
