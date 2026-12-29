class Solution:
    def hIndex(self, citations):
        best = 0
        for h in range(1, len(citations) + 1):
            c = 0
            for x in citations:
                if x >= h:
                    c += 1
            if c >= h:
                best = h
        return best
