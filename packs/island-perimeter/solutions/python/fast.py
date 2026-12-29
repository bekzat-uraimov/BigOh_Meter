class Solution:
    def islandPerimeter(self, grid):
        total = 0
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if x:
                    total += 4
                    if i and grid[i - 1][j]:
                        total -= 2
                    if j and row[j - 1]:
                        total -= 2
        return total
