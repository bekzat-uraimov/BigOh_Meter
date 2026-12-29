class Solution:
    def islandPerimeter(self, grid):
        land = [(i, j) for i, row in enumerate(grid) for j, x in enumerate(row) if x]
        return sum((i + a, j + b) not in land for i, j in land for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
