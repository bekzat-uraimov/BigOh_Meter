class Solution:
    def spiralOrder(self, matrix):
        out = []
        while matrix:
            out += matrix[0]
            rest = matrix[1:]
            if not rest:
                break
            matrix = [[rest[i][j] for i in range(len(rest))] for j in range(len(rest[0]) - 1, -1, -1)]
        return out
