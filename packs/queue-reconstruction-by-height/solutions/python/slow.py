class Solution:
    def reconstructQueue(self, people):
        left, out = [list(p) for p in people], []
        while left:
            ok = [p for p in left if sum(q[0] >= p[0] for q in out) == p[1]]
            best = min(ok)
            left.remove(best)
            out.append(best)
        return out
