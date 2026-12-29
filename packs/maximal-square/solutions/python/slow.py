class Solution:
    def maximalSquare(self, matrix):
        m, n, best = len(matrix), len(matrix[0]), 0
        for i in range(m):
            for j in range(n):
                k = 1
                while i + k <= m and j + k <= n and all(matrix[i + a][j + b] == '1' for a in range(k) for b in range(k)):
                    best = max(best, k)
                    k += 1
        return best * best
