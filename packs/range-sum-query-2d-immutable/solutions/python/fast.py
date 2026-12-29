class NumMatrix:
    def __init__(self, matrix):
        n = len(matrix[0])
        self.p = [[0] * (n + 1)]
        for row in matrix:
            s, up = 0, self.p[-1]
            new = [0]
            for j, x in enumerate(row):
                s += x
                new.append(up[j + 1] + s)
            self.p.append(new)

    def sumRegion(self, row1, col1, row2, col2):
        p = self.p
        return p[row2 + 1][col2 + 1] - p[row1][col2 + 1] - p[row2 + 1][col1] + p[row1][col1]
