class Solution:
    def rotate(self, matrix):
        n = len(matrix)
        new = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                new[j][n - 1 - i] = matrix[i][j]
        for i in range(n):
            for j in range(n):
                matrix[i][j] = new[i][j]
