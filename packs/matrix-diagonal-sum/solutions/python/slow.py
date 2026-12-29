class Solution:
    def diagonalSum(self, mat):
        n, s = len(mat), 0
        for i in range(n):
            for j in range(n):
                if i == j or i + j == n - 1:
                    s += mat[i][j]
        return s
