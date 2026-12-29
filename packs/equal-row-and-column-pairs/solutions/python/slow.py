class Solution:
    def equalPairs(self, grid):
        n = len(grid)
        return sum(all(grid[i][k] == grid[k][j] for k in range(n)) for i in range(n) for j in range(n))
