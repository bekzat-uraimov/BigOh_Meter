class Solution:
    def updateMatrix(self, mat):
        zeros = [(i, j) for i, row in enumerate(mat) for j, x in enumerate(row) if x == 0]
        return [[min(abs(i - a) + abs(j - b) for a, b in zeros) for j in range(len(mat[0]))] for i in range(len(mat))]
