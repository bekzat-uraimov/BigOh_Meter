class Solution:
    def longestIncreasingPath(self, matrix):
        m, n = len(matrix), len(matrix[0])
        def go(i, j):
            best = 0
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < m and 0 <= b < n and matrix[a][b] > matrix[i][j]:
                    best = max(best, go(a, b))
            return 1 + best
        return max(go(i, j) for i in range(m) for j in range(n))
