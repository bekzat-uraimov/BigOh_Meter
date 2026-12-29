class Solution:
    def diagonalSum(self, mat):
        n = len(mat)
        s = sum(mat[i][i] + mat[i][n - 1 - i] for i in range(n))
        return s - mat[n // 2][n // 2] if n % 2 else s
