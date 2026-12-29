class NumMatrix:
    def __init__(self, matrix):
        self.m = matrix

    def sumRegion(self, row1, col1, row2, col2):
        s = 0
        for i in range(row1, row2 + 1):
            for j in range(col1, col2 + 1):
                s += self.m[i][j]
        return s
