class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        def go(x, left):
            if x == dst:
                return 0
            if left < 0:
                return float('inf')
            return min((w + go(b, left - 1) for a, b, w in flights if a == x), default=float('inf'))
        r = go(src, k)
        return r if r < float('inf') else -1
