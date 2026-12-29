class Solution:
    def setZeroes(self, matrix):
        copy = [row[:] for row in matrix]
        m, n = len(matrix), len(matrix[0])
        for i in range(m):
            for j in range(n):
                if copy[i][j] == 0:
                    for k in range(n):
                        matrix[i][k] = 0
                    for k in range(m):
                        matrix[k][j] = 0
