class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        cells = [0]
        for i, row in enumerate(reversed(board)):
            cells += row if i % 2 == 0 else row[::-1]
        seen, level, moves = {1}, [1], 0
        while level:
            nxt = []
            for x in level:
                if x == n * n:
                    return moves
                for y in range(x + 1, min(x + 6, n * n) + 1):
                    if cells[y] != -1:
                        y = cells[y]
                    if y not in seen:
                        seen.add(y)
                        nxt.append(y)
            level = nxt
            moves += 1
        return -1
