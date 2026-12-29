class Solution:
    def isToeplitzMatrix(self, matrix):
        m, n = len(matrix), len(matrix[0])
        for i in range(m):
            for j in range(n):
                for a in range(m):
                    for b in range(n):
                        if i - j == a - b and matrix[i][j] != matrix[a][b]:
                            return False
        return True
