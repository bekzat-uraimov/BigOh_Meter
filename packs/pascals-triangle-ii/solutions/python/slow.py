class Solution:
    def getRow(self, rowIndex):
        def c(n, k):
            return 1 if k in (0, n) else c(n - 1, k - 1) + c(n - 1, k)
        return [c(rowIndex, k) for k in range(rowIndex + 1)]
