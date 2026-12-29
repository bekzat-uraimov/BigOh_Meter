class Solution:
    def maximalRectangle(self, matrix):
        if not matrix:
            return 0
        m, n, best = len(matrix), len(matrix[0]), 0
        for i in range(m):
            for j in range(n):
                width = n
                for a in range(i, m):
                    w = 0
                    while w < width and j + w < n and matrix[a][j + w] == '1':
                        w += 1
                    width = w
                    if not w:
                        break
                    best = max(best, w * (a - i + 1))
        return best
