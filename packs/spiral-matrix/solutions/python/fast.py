class Solution:
    def spiralOrder(self, matrix):
        t, b, l, r = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
        out = []
        while t <= b and l <= r:
            for c in range(l, r + 1):
                out.append(matrix[t][c])
            t += 1
            for i in range(t, b + 1):
                out.append(matrix[i][r])
            r -= 1
            if t <= b:
                for c in range(r, l - 1, -1):
                    out.append(matrix[b][c])
                b -= 1
            if l <= r:
                for i in range(b, t - 1, -1):
                    out.append(matrix[i][l])
                l += 1
        return out
