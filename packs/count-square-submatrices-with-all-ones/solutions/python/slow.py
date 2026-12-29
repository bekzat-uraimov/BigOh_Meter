class Solution:
    def countSquares(self, matrix):
        m, n, c = len(matrix), len(matrix[0]), 0
        for i in range(m):
            for j in range(n):
                k = 1
                while i + k <= m and j + k <= n and all(matrix[i + a][j + b] for a in range(k) for b in range(k)):
                    c += 1
                    k += 1
        return c
