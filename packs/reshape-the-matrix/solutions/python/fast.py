class Solution:
    def matrixReshape(self, mat, r, c):
        if r * c != len(mat) * len(mat[0]):
            return mat
        a = [x for row in mat for x in row]
        return [a[i:i + c] for i in range(0, len(a), c)]
