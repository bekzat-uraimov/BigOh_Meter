class Solution:
    def numIslands(self, grid):
        m, n, count = len(grid), len(grid[0]), 0
        seen = []
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '0' or (i, j) in seen:
                    continue
                count += 1
                seen.append((i, j))
                todo = [(i, j)]
                while todo:
                    x, y = todo.pop()
                    for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= a < m and 0 <= b < n and grid[a][b] == '1' and (a, b) not in seen:
                            seen.append((a, b))
                            todo.append((a, b))
        return count
