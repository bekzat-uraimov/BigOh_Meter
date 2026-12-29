class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.a = list(nums)

    def add(self, val):
        self.a.append(val)
        return sorted(self.a, reverse=True)[self.k - 1]
