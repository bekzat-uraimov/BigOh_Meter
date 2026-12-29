class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        cells = [0]
        for i, row in enumerate(reversed(board)):
            cells += row if i % 2 == 0 else row[::-1]
        dist = [float('inf')] * (n * n + 1)
        dist[1], changed = 0, True
        while changed:
            changed = False
            for x in range(n * n, 0, -1):
                for y in range(x + 1, min(x + 6, n * n) + 1):
                    z = y if cells[y] == -1 else cells[y]
                    if dist[x] + 1 < dist[z]:
                        dist[z] = dist[x] + 1
                        changed = True
        return dist[-1] if dist[-1] < float('inf') else -1
