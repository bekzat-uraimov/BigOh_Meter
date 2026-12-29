class Solution:
    def construct(self, grid):
        n = len(grid)
        total = sum(sum(row) for row in grid)
        if total in (0, n * n):
            return Node(total > 0, True, None, None, None, None)
        h = n // 2
        parts = [[row[:h] for row in grid[:h]], [row[h:] for row in grid[:h]],
                 [row[:h] for row in grid[h:]], [row[h:] for row in grid[h:]]]
        return Node(True, False, *[self.construct(p) for p in parts])
