class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):
        order, heap, i = sorted(zip(capital, profits)), [], 0
        for _ in range(k):
            while i < len(order) and order[i][0] <= w:
                heapq.heappush(heap, -order[i][1])
                i += 1
            if not heap:
                break
            w -= heapq.heappop(heap)
        return w
