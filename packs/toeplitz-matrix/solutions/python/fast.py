class Solution:
    def isToeplitzMatrix(self, matrix):
        return all(a[:-1] == b[1:] for a, b in zip(matrix, matrix[1:]))
