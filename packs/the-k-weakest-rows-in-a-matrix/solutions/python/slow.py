class Solution:
    def kWeakestRows(self, mat, k):
        out = []
        for _ in range(k):
            best = None
            for i, row in enumerate(mat):
                if i not in out and (best is None or sum(row) < sum(mat[best])):
                    best = i
            out.append(best)
        return out
