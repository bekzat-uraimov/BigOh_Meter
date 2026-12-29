class Solution:
    def generateMatrix(self, n):
        a, lo = [[n * n]], n * n
        while lo > 1:
            lo, hi = lo - len(a), lo
            rot = [[a[i][j] for i in range(len(a) - 1, -1, -1)] for j in range(len(a[0]))]
            a = [list(range(lo, hi))] + rot
        return a
