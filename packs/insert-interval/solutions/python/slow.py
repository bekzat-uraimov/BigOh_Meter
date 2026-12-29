class Solution:
    def insert(self, intervals, newInterval):
        out = []
        for a, b in intervals + [newInterval]:
            rest = []
            for c, d in out:
                if c <= b and a <= d:
                    a, b = min(a, c), max(b, d)
                else:
                    rest.append([c, d])
            out = rest + [[a, b]]
        return sorted(out)
