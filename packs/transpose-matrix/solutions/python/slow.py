class Solution:
    def transpose(self, matrix):
        out = []
        for j in range(len(matrix[0])):
            row = []
            for i in range(len(matrix)):
                copy = []
                for x in row:
                    copy.append(x)
                copy.append(matrix[i][j])
                row = copy
            out.append(row)
        return out
