class Solution:
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        def go(i, j):
            if j < 0 or j == n:
                return float('inf')
            if i == n - 1:
                return matrix[i][j]
            return matrix[i][j] + min(go(i + 1, j - 1), go(i + 1, j), go(i + 1, j + 1))
        return min(go(0, j) for j in range(n))
