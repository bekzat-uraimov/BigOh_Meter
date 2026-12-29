class Solution:
    def kWeakestRows(self, mat, k):
        def ones(row):
            l, r = 0, len(row)
            while l < r:
                m = (l + r) // 2
                if row[m]:
                    l = m + 1
                else:
                    r = m
            return l
        return [i for _, i in heapq.nsmallest(k, ((ones(row), i) for i, row in enumerate(mat)))]
