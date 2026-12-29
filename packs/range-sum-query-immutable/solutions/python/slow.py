class NumArray:
    def __init__(self, nums):
        self.a = nums

    def sumRange(self, left, right):
        s = 0
        for i in range(left, right + 1):
            s += self.a[i]
        return s
