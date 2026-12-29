class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)
        if grid[0][0] or grid[-1][-1]:
            return -1
        dist = {(i, j): float('inf') for i in range(n) for j in range(n) if not grid[i][j]}
        dist[n - 1, n - 1], changed = 1, True
        while changed:
            changed = False
            for i, j in dist:
                for a in (-1, 0, 1):
                    for b in (-1, 0, 1):
                        if dist.get((i + a, j + b), float('inf')) + 1 < dist[i, j]:
                            dist[i, j] = dist[i + a, j + b] + 1
                            changed = True
        return dist[0, 0] if dist[0, 0] < float('inf') else -1
