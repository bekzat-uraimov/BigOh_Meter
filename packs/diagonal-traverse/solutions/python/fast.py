class Solution:
    def findDiagonalOrder(self, mat):
        m, n, out, i, j = len(mat), len(mat[0]), [], 0, 0
        for _ in range(m * n):
            out.append(mat[i][j])
            if (i + j) % 2 == 0:
                if j == n - 1:
                    i += 1
                elif i == 0:
                    j += 1
                else:
                    i, j = i - 1, j + 1
            elif i == m - 1:
                j += 1
            elif j == 0:
                i += 1
            else:
                i, j = i + 1, j - 1
        return out
