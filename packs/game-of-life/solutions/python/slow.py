class Solution:
    def gameOfLife(self, board):
        m, n = len(board), len(board[0])
        live = [(i, j) for i in range(m) for j in range(n) if board[i][j]]
        for i in range(m):
            for j in range(n):
                c = sum((i + a, j + b) in live for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
                board[i][j] = int(c == 3 or (c == 2 and (i, j) in live))
