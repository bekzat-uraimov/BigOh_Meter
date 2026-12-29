class Solution:
    def longestIncreasingPath(self, matrix):
        m, n = len(matrix), len(matrix[0])
        best, dp = 0, [[1] * n for _ in range(m)]
        for x, i, j in sorted((matrix[i][j], i, j) for i in range(m) for j in range(n)):
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < m and 0 <= b < n and matrix[a][b] < x and dp[a][b] >= dp[i][j]:
                    dp[i][j] = dp[a][b] + 1
            best = max(best, dp[i][j])
        return best
