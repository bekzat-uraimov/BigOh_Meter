class Solution:
    def updateMatrix(self, mat):
        m, n = len(mat), len(mat[0])
        dist = [[0 if x == 0 else -1 for x in row] for row in mat]
        q = [(i, j) for i in range(m) for j in range(n) if mat[i][j] == 0]
        for i, j in q:
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and dist[x][y] < 0:
                    dist[x][y] = dist[i][j] + 1
                    q.append((x, y))
        return dist
