class Solution:
    def matrixReshape(self, mat, r, c):
        if r * c != len(mat) * len(mat[0]):
            return mat
        a = []
        for row in mat:
            a = a + row
        out = []
        for _ in range(r):
            row = []
            for _ in range(c):
                row.append(a[0])
                a = a[1:]
            out.append(row)
        return out
