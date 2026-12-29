class NumArray:
    def __init__(self, nums):
        self.p = [0] + list(itertools.accumulate(nums))

    def sumRange(self, left, right):
        return self.p[right + 1] - self.p[left]
