class Solution:
    def countNegatives(self, grid):
        c = 0
        for row in grid:
            for x in row:
                if x < 0:
                    c += 1
        return c
