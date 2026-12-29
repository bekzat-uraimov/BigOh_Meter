class Solution:
    def findDiagonalOrder(self, mat):
        m, n, out = len(mat), len(mat[0]), []
        for d in range(m + n - 1):
            part = [mat[i][j] for i in range(m) for j in range(n) if i + j == d]
            out += part if d % 2 else part[::-1]
        return out
