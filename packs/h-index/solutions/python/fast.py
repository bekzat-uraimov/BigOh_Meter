class Solution:
    def hIndex(self, citations):
        n = len(citations)
        cnt = [0] * (n + 1)
        for c in citations:
            cnt[min(c, n)] += 1
        papers = 0
        for h in range(n, -1, -1):
            papers += cnt[h]
            if papers >= h:
                return h
