class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.h = heapq.nlargest(k, nums)
        heapq.heapify(self.h)

    def add(self, val):
        if len(self.h) < self.k:
            heapq.heappush(self.h, val)
        else:
            heapq.heappushpop(self.h, val)
        return self.h[0]
