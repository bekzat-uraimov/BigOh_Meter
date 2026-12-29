class Solution:
    def lastStoneWeight(self, stones):
        h = [-x for x in stones]
        heapq.heapify(h)
        while len(h) > 1:
            a = heapq.heappop(h)
            d = a - h[0]
            if d:
                heapq.heapreplace(h, d)
            else:
                heapq.heappop(h)
        return -h[0] if h else 0
