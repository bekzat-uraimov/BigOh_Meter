class Solution:
    def largestIsland(self, grid):
        n, size = len(grid), {0: 0}
        def around(i, j):
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < n and 0 <= y < n:
                    yield x, y
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    tag = len(size) + 1
                    grid[i][j], st = tag, [(i, j)]
                    for c in st:
                        for x, y in around(*c):
                            if grid[x][y] == 1:
                                grid[x][y] = tag
                                st.append((x, y))
                    size[tag] = len(st)
        best = max(size.values())
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    best = max(best, 1 + sum(size[t] for t in {grid[x][y] for x, y in around(i, j)}))
        return best
